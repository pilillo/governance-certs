# Testing and red teaming

**Why it matters:** EXIN tests which attack fits which kind of AI, and ISACA expects a testing programme.

## Which test for which AI?
| Predictive AI | Generative AI |
|---|---|
| Evasion | Prompt injection |
| Model exfiltration | Sensitive data output |
| Model poisoning | Insecure output handling |

## The process
<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="Scope (rules, contacts) → Threats (what to test) → Attack (many variants) → Measure (rate x impact) → Fix (regression test)"><rect class="b" x="10" y="20" width="108" height="60" rx="5"/><text x="64" y="46" text-anchor="middle">Scope</text><text class="m" x="64" y="66" text-anchor="middle" font-size="12">rules, contacts</text><path class="ln" d="M118 50h20"/><rect class="b" x="138" y="20" width="108" height="60" rx="5"/><text x="192" y="46" text-anchor="middle">Threats</text><text class="m" x="192" y="66" text-anchor="middle" font-size="12">what to test</text><path class="ln" d="M246 50h20"/><rect class="o" x="266" y="20" width="108" height="60" rx="5"/><text x="320" y="46" text-anchor="middle">Attack</text><text x="320" y="66" text-anchor="middle" font-size="12">many variants</text><path class="ln" d="M374 50h20"/><rect class="y" x="394" y="20" width="108" height="60" rx="5"/><text class="ty" x="448" y="46" text-anchor="middle">Measure</text><text class="ty" x="448" y="66" text-anchor="middle" font-size="12">rate x impact</text><path class="ln" d="M502 50h20"/><rect class="g" x="522" y="20" width="108" height="60" rx="5"/><text class="ty" x="576" y="46" text-anchor="middle">Fix</text><text class="ty" x="576" y="66" text-anchor="middle" font-size="12">regression test</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">A finding is closed when a repeated test proves it.</text></svg></div>

## Different from a penetration test
- It also tests **behaviour**: harmful content, leaks, bias
- Results vary, so attacks are **repeated** and reported as a **success rate**
- It tests the model *and* the application with its tools and data

3 successes in 100 attempts sounds low. An attacker simply tries 100 times.

## Tools and people
Scanners such as garak send hundreds of known attacks and fit into the pipeline. People find new, context-specific ones. You need both.

## Rules of engagement
Written permission, systems in scope, permitted methods, time frame, emergency contact, handling of data found.

## Exam traps
- Prompt injection is the wrong test for an image classifier.
- Safety: harm without an attacker. Security: harm by an attacker. Test both.
- A model update can reopen old gaps.

## Recap
- The test fits the type of AI.
- Repeat and measure the rate.
- Every finding becomes a regression test.
