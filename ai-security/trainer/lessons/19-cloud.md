# AI in the cloud

**Why it matters:** CSA's TAISE has its own module on this, and nearly all AI runs in somebody's cloud.

## Who is responsible?
<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="SaaS assistant (you: users, data, settings) → Model by API (+ application, prompts) → Own hosting (+ model, system, network)"><rect class="g" x="10" y="20" width="193.333" height="60" rx="5"/><text class="ty" x="106.667" y="46" text-anchor="middle">SaaS assistant</text><text class="ty" x="106.667" y="66" text-anchor="middle" font-size="12">you: users, data, settings</text><path class="ln" d="M203.333 50h20"/><rect class="b" x="223.333" y="20" width="193.333" height="60" rx="5"/><text x="320" y="46" text-anchor="middle">Model by API</text><text class="m" x="320" y="66" text-anchor="middle" font-size="12">+ application, prompts</text><path class="ln" d="M416.667 50h20"/><rect class="o" x="436.667" y="20" width="193.333" height="60" rx="5"/><text x="533.333" y="46" text-anchor="middle">Own hosting</text><text x="533.333" y="66" text-anchor="middle" font-size="12">+ model, system, network</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">The further to the right, the more is your job. Data and identities are always yours.</text></svg></div>

## Two CSA frameworks
- **AI Controls Matrix (AICM)**: 243 control objectives in 18 domains, mapped to standards such as ISO 42001
- **MAESTRO**: threat modelling for agents in seven layers: Foundation Models, Data Operations, Agent Frameworks, Deployment and Infrastructure, Evaluation and Observability, Security and Compliance, Agent Ecosystem

## Frequent mistakes and what helps
| Mistake | Control |
|---|---|
| Public bucket with training data | Posture management (CSPM), checked continuously |
| Key in the notebook or image | **Workload identity**, secrets store |
| Endpoint open to the internet | **Private endpoint** plus login |
| Stolen GPU capacity | Quotas, cost alarms, short-lived keys |
| `latest` and `root` in the container | Pinned version, unprivileged user |
| Notebook next to production | Separate environments |

## Questions for the provider
Are prompts stored? Used for training? Where, for how long, and who has access? Answers belong in the **contract**.

## Exam traps
- A private endpoint doesn't replace authentication.
- A penetration test is a snapshot, CSPM runs continuously.
- The provider secures the service, and not your use of it.

## Recap
- Data, identities and configuration stay with you.
- No long-lived keys.
- Separate training and production.
