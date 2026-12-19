# Inversion, membership inference and theft

**Why it matters:** the four terms sound alike, and exams like to swap them.

## Four attacks on confidentiality
| Attack | What the attacker gets |
|---|---|
| **Membership inference** | *Was* this person in the training data? |
| **Model inversion** | *What* did the training data look like? |
| **Model extraction** (exfiltration) | A **copy of the behaviour**, by many queries |
| **Direct model leak** | The **weight file** itself |

The first two are about **data**, the last two about **the model**.

## What helps against what?
| Control | Helps against |
|---|---|
| Rate limits, monitoring use | Extraction, repeated probing |
| **Obscure confidence**: rounded or no probabilities | Extraction, inversion, membership inference |
| **Differential privacy** | Membership inference, inversion |
| Less overfitting, less data | Membership inference, inversion |
| Access control, encryption, confidential computing | Model leak |
| **Watermark** | Proof after a theft, no prevention |

## Signs in the log
Hundreds of thousands of queries, evenly spread inputs, use at night by a script, probabilities recorded: this is what extraction looks like.

## NIST's attacker goals
**Availability breakdown, integrity violation, privacy compromise** and, for generative AI, **misuse enablement**.

## Exam traps
- "Was the person included?" is membership inference. "Reconstruct the face" is inversion.
- Differential privacy limits what can be learnt about *one* record. It isn't encryption.
- A stolen file is a conventional leak. Rate limits don't help.

## Recap
- Membership: whether. Inversion: what. Extraction: the model.
- Less detail in the answer, less for the attacker.
- Watermarks prove, they don't protect.
