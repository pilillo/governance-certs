# Governing design, data and training

**Why it matters:** domain III of the AIGP and domain 4 at PECB. Errors made here cost the most later.

## Before the first line of code
1. Which **problem** do we solve, and do we need AI?
2. Who is **affected**? Involve them.
3. **Impact assessment**: benefits, harm, measures
4. **Success criteria** and thresholds set beforehand

Risk = **probability × severity** of harm. Then: avoid, reduce through safeguards, inform and train. Whatever is left is the **residual risk**, which someone must consciously accept.

## Data
- **Rights**: licence, copyright, personal data. Public isn't a licence.
- **Lineage and provenance**: origin, changes, use
- **Quality**: representative, correct, current
- **Labels**: clear guidelines, several annotators

## Three data sets
| Set | For |
|---|---|
| Training | learning |
| Validation | tuning, choosing a model |
| **Test** | independent final check |

Whoever tunes on the test set fools themselves.

## Reading results
- **Overfitting**: great in training, poor on new data
- **Accuracy** misleads with rare events: 99.9% and still no patient found
- **Recall**: how many real cases did we find? Vital in cancer screening.
- **Precision**: how many alarms were real?
- Fairness metrics can contradict each other: choose by context and **document** it.

## Exam traps
- More data isn't automatically better data.
- A data set on the internet isn't free to use.

## Recap
- Purpose first, then the model.
- Keep the test set independent.
- Choose metrics according to the cost of errors.
