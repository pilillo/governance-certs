# Testing, securing and releasing

**Why it matters:** this is where good intentions become evidence, and where the attacks come from that exams like to ask about.

## What is tested?
Function, performance **by group**, bias, robustness, security, interpretability. **Red teaming** means experts attack the system deliberately.

## Know the attacks
| Attack | What happens | Phase |
|---|---|---|
| **Data poisoning** | manipulated training data | training |
| **Evasion**, adversarial examples | deceptive inputs | use |
| **Prompt injection** | instructions hidden in input or documents | use |
| **Membership inference** | reveals whether a person was in the training data | use |
| **Model extraction** | copying the model through queries | use |

Against prompt injection: few permissions, separate data from instructions, approval for sensitive steps.

## Documentation
A **model card** states purpose, results (also by group) and limits. **Versioning** of data, code and model makes results reproducible. Retraining means: check, approve and document again.

## Release
A **release gate** checks criteria set beforehand: tests passed, residual risk accepted, documentation ready, oversight and monitoring in place. "No" must be a possible answer.

Careful ways into production:
- **Shadow deployment**: runs in parallel, without effect
- **Canary release**: first a small share of real cases

## Explainable or interpretable? (NIST)
**Explainability**: *how* does the system work? **Interpretability**: what does the result *mean* in its context? Transparency answers *what happened*.

## Exam traps
- A model card isn't a certificate of conformity.
- Poisoning hits the training, evasion the use.

## Recap
- Test by group and under attack.
- Versions, model card, change management.
- Gate first, then shadow or canary.
