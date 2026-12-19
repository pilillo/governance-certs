# Responsible and explainable AI

**Why it matters:** TAISE has its own module on it, and SecAI+ lists these principles by name.

## The principles
| Principle | Test question |
|---|---|
| **Fairness** | Are results equally good across groups? |
| **Reliability and safety** | Does it work when things get unusual? |
| **Transparency** | Do people know that it's AI, and its limits? |
| **Explainability** | Can you say why *this* result came out? |
| **Privacy and security** | Are data and system protected? |
| **Inclusiveness** | Does it work for everyone it's meant for? |
| **Accountability** | **Who** answers for it? |

## Proxies
If you delete "gender", the model can still infer it from hobbies or gaps in a CV. So **measure results by group**.

## Explainability and security
- **Useful**: an explanation shows that a model decides by a watermark. That can be a spurious correlation or a **backdoor**.
- **Risky**: very detailed explanations help attackers to imitate or fool the model. Adapt the depth to the audience.

## Overreliance
People accept confident answers without checking. What helps: show sources and uncertainty, require checks for important decisions, train users. OWASP covers this under **misinformation**.

## Conflicting aims
More fairness can cost accuracy, more explanation can cost security. There's no formula: weigh it up, decide, **document**.

## Awareness by role
Users: data and checking. Developers: secure design. Managers: decisions and accountability.

## Exam traps
- Transparency is about the system, explainability about one result.
- Harm without an attacker is a safety and reliability issue.
- An average hides badly served groups.

## Recap
- Deleting a column doesn't remove bias.
- Explain enough, not everything.
- People are accountable, systems aren't.
