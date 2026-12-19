# The AI supply chain

**Why it matters:** hardly anybody trains from scratch. You take over models, data sets, adapters and libraries, along with their problems.

<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="Base model (from a hub) → Adapter (LoRA) → Data set (download) → Libraries (packages) → Your system (inherits it all)"><rect class="o" x="10" y="20" width="108" height="60" rx="5"/><text x="64" y="46" text-anchor="middle">Base model</text><text x="64" y="66" text-anchor="middle" font-size="12">from a hub</text><path class="ln" d="M118 50h20"/><rect class="o" x="138" y="20" width="108" height="60" rx="5"/><text x="192" y="46" text-anchor="middle">Adapter</text><text x="192" y="66" text-anchor="middle" font-size="12">LoRA</text><path class="ln" d="M246 50h20"/><rect class="o" x="266" y="20" width="108" height="60" rx="5"/><text x="320" y="46" text-anchor="middle">Data set</text><text x="320" y="66" text-anchor="middle" font-size="12">download</text><path class="ln" d="M374 50h20"/><rect class="o" x="394" y="20" width="108" height="60" rx="5"/><text x="448" y="46" text-anchor="middle">Libraries</text><text x="448" y="66" text-anchor="middle" font-size="12">packages</text><path class="ln" d="M502 50h20"/><rect class="y" x="522" y="20" width="108" height="60" rx="5"/><text class="ty" x="576" y="46" text-anchor="middle">Your system</text><text class="ty" x="576" y="66" text-anchor="middle" font-size="12">inherits it all</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">A weak link upstream becomes your weakness.</text></svg></div>

## Typical dangers
| Danger | Example | Protection |
|---|---|---|
| **Code in model files** | Pickle runs code when it's loaded | safetensors, scan, sandbox |
| **Typosquatting** | A name that differs by one letter | Pin the exact source, internal registry |
| **Manipulated adapter** | A small LoRA changes behaviour | Same checks as for a full model |
| **Inherited backdoor** | Fine-tuning a poisoned base (**transfer learning attack**) | Source, tests, AI-BOM |
| **Hallucinated package** | The assistant invents a library | Allowlist, lockfile |

## Trust, but check
OWASP points out that model cards **document a model but do not prove its origin**. You need three separate checks:
1. **Origin**: signature, hash, publisher
2. **File safety**: scan and load in isolation
3. **Behaviour**: your own tests, including attacks

Downloads and stars prove popularity, not safety.

## AI-BOM
A list of models, data sets, libraries and versions. When a component turns out to be vulnerable, it tells you within minutes whether you're affected.

## Exam traps
- A safe file format doesn't make the *behaviour* safe.
- Adapters and data sets are part of the supply chain too.
- "Open source" is a licence, not a security check.

## Recap
- Check origin, file and behaviour.
- Pin versions and sign.
- Know what's inside: AI-BOM.
