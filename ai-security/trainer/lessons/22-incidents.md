# AI incident response

**Why it matters:** EXIN, ISACA and CompTIA all ask for the right order: contain first, then analyse.

<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="Prepare (plan, contacts) → Detect (alarm, report) → Contain (rights, tools) → Recover (clean, test) → Improve (rules, tests)"><rect class="b" x="10" y="20" width="108" height="60" rx="5"/><text x="64" y="46" text-anchor="middle">Prepare</text><text class="m" x="64" y="66" text-anchor="middle" font-size="12">plan, contacts</text><path class="ln" d="M118 50h20"/><rect class="o" x="138" y="20" width="108" height="60" rx="5"/><text x="192" y="46" text-anchor="middle">Detect</text><text x="192" y="66" text-anchor="middle" font-size="12">alarm, report</text><path class="ln" d="M246 50h20"/><rect class="r" x="266" y="20" width="108" height="60" rx="5"/><text x="320" y="46" text-anchor="middle">Contain</text><text x="320" y="66" text-anchor="middle" font-size="12">rights, tools</text><path class="ln" d="M374 50h20"/><rect class="y" x="394" y="20" width="108" height="60" rx="5"/><text class="ty" x="448" y="46" text-anchor="middle">Recover</text><text class="ty" x="448" y="66" text-anchor="middle" font-size="12">clean, test</text><path class="ln" d="M502 50h20"/><rect class="g" x="522" y="20" width="108" height="60" rx="5"/><text class="ty" x="576" y="46" text-anchor="middle">Improve</text><text class="ty" x="576" y="66" text-anchor="middle" font-size="12">rules, tests</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Contain from outside the agent, and secure evidence at the same time.</text></svg></div>

## What's different with AI
| Step | AI-specific |
|---|---|
| **Contain** | Revoke credentials, block tools, isolate sessions, switch to a fallback |
| **Evidence** | Prompts, sources, tool calls, **memory**, model and prompt version |
| **Clean up** | Remove poisoned documents and **rebuild the index**, clear memory |
| **Recover** | Return to a trusted version, repeat the attack as a test |
| **Report** | Check privacy law, AI law and contracts |

## NIST SP 800-61 Revision 3
It organises incident response by the functions of the **Cybersecurity Framework 2.0**: Govern, Identify, Protect, Detect, Respond, Recover. Lessons learnt flow back all the time, and not only at the end.

## Business continuity
What happens if the model fails? Plan and **test** a second model, a simpler rule or manual work. Another model behaves differently, so test it beforehand.

## Exam traps
- Don't ask a hijacked agent to stop. Take away its rights.
- Switching everything off at once can destroy evidence, such as the memory.
- Cleaning the source isn't enough if the index still has the old content.

## Recap
- Contain, secure, clean, test.
- Memory and versions are evidence.
- A tested fallback belongs to the plan.
