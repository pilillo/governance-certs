# Training, overfitting and drift

**Why it matters:** choices made during training decide how easily a model can be fooled or made to leak.

## Training vocabulary
| Term | Meaning |
|---|---|
| **Epoch** | One full pass through the training data |
| **Pruning** | Removes weights that contribute little |
| **Quantization** | Stores weights with lower precision |
| **Validation** | Tuning on data that isn't in the training set |
| **Fine-tuning** | Further training on a special task |

After pruning, quantization or fine-tuning, **test the security behaviour again**.

## Overfitting is also a privacy problem
An overfitted model is excellent on training data and poor on new data, because it has **memorised**. Memorised data can leak, and an attacker can find out who was in the training set (membership inference).

## Federated learning
Participants train locally and share only their **updates**. The raw data stays where it is, but:
- a malicious participant can send **poisoned updates**
- updates can reveal information about the local data

## Drift
The world changes and the model doesn't. A malware detector trained on last year's samples misses this year's. Drift can look like an attack, so **find the cause first**.

## Security, safety and classic IT
- **Security** asks how an adversary could attack the system. **Safety** asks how it could do harm even without one.
- AI systems need **conventional security plus AI-specific controls**. One doesn't replace the other.

## Exam traps
- Federated learning reduces data sharing. It doesn't remove risk.
- Quantization lowers precision, pruning removes weights.
- Drift isn't poisoning: nobody needs to have done anything.

## Recap
- Memorising helps attackers.
- Changed the model? Test again.
- Old models go blind to new attacks.
