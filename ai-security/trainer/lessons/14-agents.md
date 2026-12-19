# Agents and excessive agency

**Why it matters:** a chatbot that's wrong says something false. An agent that's wrong **does** something.

<div class="dia"><svg viewBox="0 0 640 136" role="img" aria-label="Content (untrusted) → Agent (plans) → Tools (mail, files, code) → Effect (in the real world)"><rect class="o" x="10" y="20" width="140" height="60" rx="5"/><text x="80" y="46" text-anchor="middle">Content</text><text x="80" y="66" text-anchor="middle" font-size="12">untrusted</text><path class="ln" d="M150 50h20"/><rect class="y" x="170" y="20" width="140" height="60" rx="5"/><text class="ty" x="240" y="46" text-anchor="middle">Agent</text><text class="ty" x="240" y="66" text-anchor="middle" font-size="12">plans</text><path class="ln" d="M310 50h20"/><rect class="b" x="330" y="20" width="140" height="60" rx="5"/><text x="400" y="46" text-anchor="middle">Tools</text><text class="m" x="400" y="66" text-anchor="middle" font-size="12">mail, files, code</text><path class="ln" d="M470 50h20"/><rect class="r" x="490" y="20" width="140" height="60" rx="5"/><text x="560" y="46" text-anchor="middle">Effect</text><text x="560" y="66" text-anchor="middle" font-size="12">in the real world</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Untrusted content + private data + a way out = a complete attack path. Remove one of the</text><text class="m" x="320" y="126" text-anchor="middle" font-size="13">three.</text></svg></div>

## Three causes of excessive agency
| Cause | Example | Fix |
|---|---|---|
| **Excessive functionality** | Can delete, only needs to read | Fewer tools |
| **Excessive permissions** | Uses an admin account | Read-only role, the user's rights |
| **Excessive autonomy** | Pays without asking | Approval above a limit |

## OWASP's agentic list, 2026
ASI01 Agent Goal Hijack · ASI02 Tool Misuse and Exploitation · ASI03 Identity and Privilege Abuse · ASI04 Agentic Supply Chain Vulnerabilities · ASI05 Unexpected Code Execution · ASI06 Memory and Context Poisoning · ASI07 Insecure Inter-Agent Communication · ASI08 Cascading Failures · ASI09 Human-Agent Trust Exploitation · ASI10 Rogue Agents

## Safe design
- **Limits** on steps, time, tokens and money stop loops
- Code from the agent runs in a **sandbox**, without secrets and with little network
- **Memory**: check, separate, date and be able to delete it
- Agents among themselves: own identities, **signed messages**
- The **kill switch** sits in the infrastructure, outside the agent

## Agent or not?
The name doesn't matter. Ask: can its output trigger actions? How harmful? Does untrusted data come in? Can data get out?

## Exam traps
- A strict system prompt doesn't replace missing limits.
- An agent mustn't decide for itself when approval is needed.
- People tend to trust confident agents too much: ASI09.

## Recap
- Less function, fewer rights, less autonomy.
- Hard limits outside the model.
- You must be able to stop it without its help.
