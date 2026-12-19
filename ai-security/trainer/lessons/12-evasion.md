# Evasion and adversarial examples

**Why it matters:** EXIN devotes its largest block to attacks through input, and evasion is the classic one for predictive AI.

<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="Image (cat 98%) → + noise (invisible change) → Model (unchanged) → Result (toaster 97%)"><rect class="b" x="10" y="20" width="140" height="60" rx="5"/><text x="80" y="46" text-anchor="middle">Image</text><text class="m" x="80" y="66" text-anchor="middle" font-size="12">cat 98%</text><path class="ln" d="M150 50h20"/><rect class="r" x="170" y="20" width="140" height="60" rx="5"/><text x="240" y="46" text-anchor="middle">+ noise</text><text x="240" y="66" text-anchor="middle" font-size="12">invisible change</text><path class="ln" d="M310 50h20"/><rect class="y" x="330" y="20" width="140" height="60" rx="5"/><text class="ty" x="400" y="46" text-anchor="middle">Model</text><text class="ty" x="400" y="66" text-anchor="middle" font-size="12">unchanged</text><path class="ln" d="M470 50h20"/><rect class="r" x="490" y="20" width="140" height="60" rx="5"/><text x="560" y="46" text-anchor="middle">Result</text><text x="560" y="66" text-anchor="middle" font-size="12">toaster 97%</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Evasion changes the input. The model itself stays the same.</text></svg></div>

## What does the attacker know?
| Type | Knowledge |
|---|---|
| **Zero-knowledge** (black box) | Only input and output |
| **Partial-knowledge** (grey box) | Something, such as architecture or data |
| **Perfect-knowledge** (white box) | Everything, including the weights |
| **Transfer attack** | Practises on a similar model, then attacks yours |
| **Evasion after poisoning** | Uses a trigger planted earlier |

## Examples
- Malware changed slightly until the scanner says "harmless"
- **Stickers on a stop sign**: a physical attack
- Spam with odd spelling

## Attacks on availability
**Sponge inputs** force extreme computation. The AI Exchange speaks of **AI resource exhaustion**, and OWASP's LLM list of unbounded consumption.

## Countermeasures
- **Adversarial training**: learning with manipulated examples
- Detecting odd input, and preparing input so that small changes are lost
- **Rate limits** and monitoring against trial and error
- A second, different signal, such as another sensor

## Exam traps
- Rate limits don't stop a transfer attack: the attacker practises elsewhere.
- High confidence isn't proof against evasion.
- Adversarial training helps against known patterns and can cost accuracy.

## Recap
- Evasion in operation, poisoning in training.
- Secrecy isn't enough because of transfer attacks.
- Combine robustness, limits and monitoring.
