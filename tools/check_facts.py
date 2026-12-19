#!/usr/bin/env python3
"""Check a course's facts against downloaded official sources.

Usage: python3 check_facts.py <course_dir> [--fetch]

Reads <course_dir>/facts.json:
{
  "sources": {"consumer-config": "https://docs.example.com/consumer-configs.html"},
  "facts": [
    {"claim":  "max.poll.interval.ms defaults to 5 minutes",
     "source": "consumer-config",
     "section": "max.poll.interval.ms",
     "quote":  "Default: 300000 (5 minutes)",
     "in":     ["max.poll.interval.ms, default 300000 (5 minutes)"]}
  ]
}

- "quote" must appear in the source page's text. "..." skips text between parts.
- "section" (recommended for reference pages) limits the search to the section whose
  heading is exactly that text, e.g. the setting's name. Without it, "..." spans at most
  300 characters (change with "gap"), so parts can't match in unrelated places.
- Each "in" snippet must appear in the course (course.json or lessons/*.md), so a fact
  is tied to the exact words that state it. If that wording is edited, the check fails
  until you re-verify the fact and update the snippet.

--fetch downloads every source again into <course_dir>/sources/<id>.txt (plain text,
first line records the URL and date). Without it, the saved copies are used, so the
check is repeatable offline and the evidence is kept with the course.
Exit code 1 if any fact fails.
"""
import datetime, glob, html, json, os, re, sys, urllib.request


def to_text(raw):
    """Plain text, one heading per line marked with '§ ' (h1-h6 and dt), so facts can be
    scoped to the section about one setting, command or term."""
    raw = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1>", " ", raw)
    # EUR-Lex/Cellar marks "Article 5" and "ANNEX III" with a class instead of a heading
    raw = re.sub(r'(?is)<p\b[^>]*class="(?:title-article-norm|title-annex-1|oj-ti-art|oj-doc-ti|ti-art)"[^>]*>(.*?)</p>', r"<h3>\1</h3>", raw)
    raw = re.sub(r"(?is)<(h[1-6]|dt)\b[^>]*>(.*?)</\1>",
                 lambda m: "\n\u00a7 " + re.sub(r"(?s)<[^>]+>", " ", m.group(2)) + "\n", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = re.sub(r"[\u25ba\u25bc][A-Z]\d*", " ", raw)  # amendment marks (B, M1) in consolidated EU law
    lines = (re.sub(r"\s+", " ", l).strip() for l in html.unescape(raw).split("\n"))
    return "\n".join(l for l in lines if l)


def sections(text):
    """{normalized heading: [section text, ...]} for a saved source. Consecutive headings with
    nothing between them (aliases such as "-d" and "--delete") share the text that follows."""
    pairs, head, buf = [], None, []
    for line in text.split("\n"):
        if line.startswith("\u00a7 "):
            if head is not None:
                pairs.append([head, norm(" ".join(buf))])
            head, buf = hnorm(line[2:]), []
        else:
            buf.append(line)
    if head is not None:
        pairs.append([head, norm(" ".join(buf))])
    for i in range(len(pairs) - 2, -1, -1):
        if not pairs[i][1]:
            pairs[i][1] = pairs[i + 1][1]
    out = {}
    for h, t in pairs:
        out.setdefault(h, []).append(t)
    return out


def hnorm(s):
    """Normalise a heading, keeping case: options like -s and -S are different things."""
    return re.sub(r"\s+", " ", re.sub("[\ue000-\uf8ff\u00b6]", "", s)).strip()


def norm(s):
    s = re.sub("[-¶]", "", s)  # icon-font glyphs and pilcrows that docs put in headings
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ").replace("`", "")
    return re.sub(r"\s+", " ", s).strip().lower()


def contains(text, quote, gap=300):
    """True if quote appears in text. '...' in quote stands for at most `gap` characters,
    so a setting's name and its default must sit close together, not anywhere on the page."""
    parts = [re.escape(p.strip()) for p in norm(quote).split("...") if p.strip()]
    return bool(parts) and re.search((".{0,%d}?" % gap).join(parts), text) is not None


def fetch(url, tries=4):
    """Download politely: a pause before each request, and a longer wait and retry on 429/5xx.
    Returns plain text. The Accept headers make the EU Publications Office (Cellar) return English XHTML."""
    import subprocess, time, urllib.error
    for i in range(tries):
        time.sleep(1.0 * (3 ** i))  # 1 s, then 3 s, 9 s, 27 s
        req = urllib.request.Request(url, headers={"User-Agent": "sprint-trainer-factcheck/1.0",
            "Accept": "application/xhtml+xml, text/html;q=0.9, */*;q=0.1", "Accept-Language": "eng, en;q=0.9"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data, kind, cs = r.read(), r.headers.get_content_type(), r.headers.get_content_charset()
            if kind == "application/pdf":
                out = subprocess.run(["pdftotext", "-layout", "-", "-"], input=data, capture_output=True, check=True).stdout
                return "\n".join(l.strip() for l in out.decode("utf8", "replace").split("\n") if l.strip())
            return to_text(data.decode(cs or "utf8", "replace"))
        except urllib.error.URLError as e:
            if "CERTIFICATE_VERIFY_FAILED" in str(e):  # some servers omit an intermediate certificate: curl verifies with the system's store
                out = subprocess.run(["curl", "-sfL", "-m", "60", "-A", "sprint-trainer-factcheck/1.0", url], capture_output=True, check=True).stdout
                return to_text(out.decode("utf8", "replace"))
            if not isinstance(e, urllib.error.HTTPError):
                raise
            if e.code != 429 and e.code < 500 or i == tries - 1:
                raise


def download(todo, src_dir):
    """Different servers at the same time, at most two pages of one server at once."""
    from concurrent.futures import ThreadPoolExecutor
    from urllib.parse import urlparse
    hosts = {}
    for sid, url in todo.items():
        hosts.setdefault(urlparse(url).netloc, []).append((sid, url))

    def run(items):
        for sid, url in items:
            try:
                t = fetch(url)
            except Exception as e:
                print(f"  ERROR could not download {sid} ({url}): {e}"); continue
            open(os.path.join(src_dir, f"{sid}.txt"), "w", encoding="utf8").write(f"# {url} fetched {datetime.date.today()}\n{t}\n")
            print(f"  fetched {sid}: {len(t)} characters")
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(run, [part for h in hosts.values() for part in (h[::2], h[1::2]) if part]))


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("-"):
        sys.exit(__doc__)
    d = a[0]
    F = json.load(open(os.path.join(d, "facts.json"), encoding="utf8"))
    src_dir = os.path.join(d, "sources")
    os.makedirs(src_dir, exist_ok=True)

    texts = {}
    path = lambda sid: os.path.join(src_dir, f"{sid}.txt")
    if "--fetch" in a:  # drop old copies, so a failed download can't be hidden by last week's text
        for sid in F["sources"]:
            if os.path.exists(path(sid)):
                os.remove(path(sid))
    download({s: u for s, u in F["sources"].items() if not os.path.exists(path(s))}, src_dir)
    for sid in F["sources"]:
        p = path(sid)
        if not os.path.exists(p):
            continue
        raw = open(p, encoding="utf8").read().split("\n", 1)[-1]
        texts[sid] = (norm(raw), sections(raw))

    if not os.path.exists(os.path.join(d, "course.json")):
        print("Sources saved in sources/. No course.json yet, so no facts were checked.")
        return
    course = json.load(open(os.path.join(d, "course.json"), encoding="utf8"))
    parts = []
    for q in course.get("questions", []):
        parts += [q[1], *q[2], q[3]]
    for bullets in course.get("sheets", {}).values():
        parts += bullets
    for e in course.get("exams", []):  # so facts about the real exams can be tied to the mock's settings
        parts += [f"exam {e['id']}: {e['questions']} questions, {e['minutes']} minutes", e.get("pass_note", ""), e.get("weights_note", "")]
        parts += [f"{g['name']}: {g['weight']}%" for g in e["groups"]]
    parts += [open(f, encoding="utf8").read() for f in sorted(glob.glob(os.path.join(d, "lessons", "*.md")))]
    course_text = norm("\n".join(parts))

    bad = 0
    for f in F["facts"]:
        claim, sid = f.get("claim", "?"), f.get("source")
        if sid not in F["sources"]:
            print(f"  FAIL  {claim}: unknown source '{sid}'"); bad += 1; continue
        if sid not in texts:
            print(f"  FAIL  {claim}: source '{sid}' not available"); bad += 1; continue
        whole, secs = texts[sid]
        if f.get("section"):
            scope = secs.get(hnorm(f["section"]))
            if not scope:
                print(f"  FAIL  {claim}: no section headed {f['section']!r} in {F['sources'][sid]}"); bad += 1; continue
            found = any(contains(t, f["quote"], len(t)) for t in scope)
        else:
            found = contains(whole, f["quote"], f.get("gap", 300))
        if not found:
            where = f" in section {f['section']!r}" if f.get("section") else ""
            print(f"  FAIL  {claim}: the source does not say {f['quote']!r}{where} ({F['sources'][sid]})"); bad += 1; continue
        missing = [s for s in f.get("in", []) if not contains(course_text, s)]
        if not f.get("in"):
            print(f"  FAIL  {claim}: no 'in' snippet ties it to the course text"); bad += 1
        elif missing:
            print(f"  STALE {claim}: the course no longer contains {missing[0]!r}; re-verify and update facts.json"); bad += 1
        elif "-v" in a:
            print(f"  ok    {claim}")
    n = len(F["facts"])
    print(f"Checked {n} facts against {len(F['sources'])} sources: {n - bad} OK, {bad} to fix.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
