# Monitoring and logging

**Why it matters:** attacks on AI often look like normal use. Only context shows the difference.

## What to observe
| Signal | Can indicate |
|---|---|
| Many **refusals** from one user | Jailbreak attempts |
| Sudden rise in **output tokens** or cost | Abuse, loops, stolen key |
| Evenly distributed mass queries | Model extraction |
| New or unusual **tool calls** | Hijacked agent |
| Falling **confidence** or quality | Drift, poisoning |

## What belongs in the log
Prompt, answer, **retrieved sources**, tool calls, user, model and prompt version, time. Only together do they explain an incident.

## Logs are a risk themselves
- They contain personal data and secrets: **sanitise**, encrypt, restrict, delete on schedule
- They contain text from attackers. A SOC assistant that reads logs can fall for **indirect injection**
- Protect them against changes

## Auditing quality in operation
SecAI+ lists checks for **hallucinations, accuracy, bias and fairness, and access**. They aren't one-off, because data and use change.

## Exam traps
- High confidence doesn't mean correct.
- Cost alarms reveal abuse, only hard limits stop it.
- The number of requests may be stable while consumption explodes: look at tokens.

## Recap
- Log input, sources, action and identity together.
- Treat logs as sensitive and as untrusted.
- Compare with normal use.
