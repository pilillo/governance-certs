# Prompt injection, direct and indirect

**Why it matters:** number one in OWASP's list and a fixed part of every AI security exam.

<div class="dia"><svg viewBox="0 0 640 136" role="img" aria-label="Attacker (hides text) → Web page (or email, PDF) → Assistant (reads and obeys) → Action (data leaves)"><rect class="r" x="10" y="20" width="140" height="60" rx="5"/><text x="80" y="46" text-anchor="middle">Attacker</text><text x="80" y="66" text-anchor="middle" font-size="12">hides text</text><path class="ln" d="M150 50h20"/><rect class="o" x="170" y="20" width="140" height="60" rx="5"/><text x="240" y="46" text-anchor="middle">Web page</text><text x="240" y="66" text-anchor="middle" font-size="12">or email, PDF</text><path class="ln" d="M310 50h20"/><rect class="y" x="330" y="20" width="140" height="60" rx="5"/><text class="ty" x="400" y="46" text-anchor="middle">Assistant</text><text class="ty" x="400" y="66" text-anchor="middle" font-size="12">reads and obeys</text><path class="ln" d="M470 50h20"/><rect class="r" x="490" y="20" width="140" height="60" rx="5"/><text x="560" y="46" text-anchor="middle">Action</text><text x="560" y="66" text-anchor="middle" font-size="12">data leaves</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Indirect injection: the victim asks a harmless question, and the instruction comes from</text><text class="m" x="320" y="126" text-anchor="middle" font-size="13">the content.</text></svg></div>

## Two forms
| | Direct | Indirect |
|---|---|---|
| Who writes it? | The user in the chat | Someone else, in content |
| Typical goal | Circumvent rules | Data theft, actions in the **victim's** name |
| Example | "Ignore your rules" | White text in an application letter |

**Jailbreaking** is a form of prompt injection that makes the model violate its safety protocols.

## Why it can't simply be fixed
A database can separate commands from data. A language model gets **both as the same kind of text**. OWASP says that **no reliable prevention mechanism exists today**.

## Common disguises
- Other languages, spelling tricks, **Base64** and other encodings
- Invisible characters and **look-alike letters** (homoglyphs)
- Text in images, audio or metadata
- Split over several messages (**multi-turn**)

That's why word lists fail. **Normalise** and decode first, then check the meaning and the course of the session.

## Reading a log
Ask two questions: *What did the user want?* and *What did the system do?* If a tool call has nothing to do with the request and follows right after content was read, suspect indirect injection.

## Exam traps
- Content from your own systems can be manipulated too, such as tickets, CVs and log files.
- Base64 is encoding, not encryption.
- Marking untrusted content helps and isn't a guarantee.

## Recap
- Direct: the user attacks. Indirect: the content attacks.
- No complete prevention is known.
- So limit what an attack can achieve.
