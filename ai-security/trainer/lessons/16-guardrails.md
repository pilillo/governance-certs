# Guardrails and AI gateways

**Why it matters:** these are SecAI+'s "security controls", and questions ask which one closes a given gap.

<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="User (prompt) → Gateway (checks, limits) → Model (answers) → Output check (schema, filter) → Application (enforces rights)"><rect class="b" x="10" y="20" width="108" height="60" rx="5"/><text x="64" y="46" text-anchor="middle">User</text><text class="m" x="64" y="66" text-anchor="middle" font-size="12">prompt</text><path class="ln" d="M118 50h20"/><rect class="g" x="138" y="20" width="108" height="60" rx="5"/><text class="ty" x="192" y="46" text-anchor="middle">Gateway</text><text class="ty" x="192" y="66" text-anchor="middle" font-size="12">checks, limits</text><path class="ln" d="M246 50h20"/><rect class="y" x="266" y="20" width="108" height="60" rx="5"/><text class="ty" x="320" y="46" text-anchor="middle">Model</text><text class="ty" x="320" y="66" text-anchor="middle" font-size="12">answers</text><path class="ln" d="M374 50h20"/><rect class="g" x="394" y="20" width="108" height="60" rx="5"/><text class="ty" x="448" y="46" text-anchor="middle">Output check</text><text class="ty" x="448" y="66" text-anchor="middle" font-size="12">schema, filter</text><path class="ln" d="M502 50h20"/><rect class="b" x="522" y="20" width="108" height="60" rx="5"/><text x="576" y="46" text-anchor="middle">Application</text><text class="m" x="576" y="66" text-anchor="middle" font-size="12">enforces rights</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Guardrails steer content. The application decides what&#x27;s allowed.</text></svg></div>

## Which control for which gap?
| Gap | Control |
|---|---|
| Known attack patterns | **Prompt firewall** |
| Too many requests | **Rate limit** |
| A single giant request | **Token limit** and input quota |
| Instructions in images | **Modality limit** |
| Unknown clients | Endpoint access control |
| Answer in the wrong form | Fixed **schema** or allowlist |
| Invented facts | **Grounding** in checked sources |

## Never trust the output
- Into SQL: use **parameters**
- Into a web page: encode it, and block external images (a Markdown image link can **leak data in its URL**)
- Into a shell: don't. Only fixed actions with checked parameters

## Testing guardrails
Measure both: attacks that get **through** and legitimate questions that are **blocked**. Too many false alarms drive users to other tools. Repeat after every model update.

## A model as a judge
A second model understands meaning better than word lists. But it costs time, makes mistakes and can be tricked as well. It's one layer, not the solution.

## Exam traps
- Rate limits count requests and token limits their size. You need both.
- Guardrails are probabilistic, permissions are deterministic.
- Don't tell an attacker which rule was triggered.

## Recap
- Limit the input, check the output, enforce rights outside.
- Different layers fail differently.
- Guardrails are tested like software.
