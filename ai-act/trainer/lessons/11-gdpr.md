# GDPR for AI

**Why it matters:** the AI Act doesn't replace data protection law. Every exam here asks how the two fit together.

## The principles (Article 5 GDPR), seen through AI
| Principle | Typical AI problem |
|---|---|
| Lawfulness, fairness, transparency | Scraped data without a legal basis |
| **Purpose limitation** | Support emails reused for training |
| **Data minimisation** | "Collect everything, the model might need it" |
| Accuracy | Wrong outputs about real people |
| Storage limitation | Training data kept forever |
| Integrity and confidentiality | Models that give away training data |
| **Accountability** | No evidence of decisions |

## Automated decisions (Article 22)
People have the right not to be subject to a decision based **solely** on automated processing with legal or similarly significant effects. Exceptions: contract, law, explicit consent. They can then at least demand **human intervention**, state their view and **contest** the decision.

A click without looking at the file is not meaningful human involvement.

## Data protection impact assessment (Article 35)
Required if processing is **likely to result in a high risk**, for example systematic, extensive profiling with significant effects. The provider's instructions for use (Article 13 AI Act) feed into it.

## Anonymous or pseudonymous?
- **Pseudonymised**: can be linked back with extra information, so the GDPR applies
- **Anonymised**: can no longer be linked, so it doesn't

Privacy-enhancing techniques: synthetic data, **federated learning**, **differential privacy**.

## Two laws, two vocabularies
| | GDPR | AI Act |
|---|---|---|
| Roles | controller, processor | provider, deployer |
| Assessment | DPIA | FRIA |
| Report | data breach: **72 hours** | serious incident: **15 / 10 / 2 days** |
| Highest fine | EUR 20 million or 4% | EUR 35 million or 7% |

## Exam traps
- High-risk under the AI Act and high risk under the GDPR are **different tests**.
- Special categories include union membership, but not bank details.
- Amendments to the GDPR were still being negotiated in December 2026. This lesson teaches the law in force.

## Recap
- New purpose: check compatibility and legal basis.
- Solely automated and significant: Article 22.
- One event can trigger two reporting duties.
