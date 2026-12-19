# Protecting data in AI systems

**Why it matters:** three of the four exams have their own block for data, and the terms must be told apart precisely.

## Three states
| State | Protection |
|---|---|
| **In transit** | TLS |
| **At rest** | Encrypted storage, managed keys |
| **In use** | **Confidential computing**: isolated hardware area |

## Making data less sensitive
| Method | Result |
|---|---|
| **Minimisation** | Only what the purpose needs |
| **Masking** | Part is hidden: •••• 1111 |
| **Redaction** | Content is removed |
| **Pseudonymisation** | Code instead of a name, **still personal data** |
| **Anonymisation** | Can no longer be traced to a person |
| **Differential privacy** | Noise limits what's learnt about one record |

## Controls of the AI Exchange
**Data minimise, allowed data, short retain, obfuscate training data**: less data, only permitted data, for a short time, made unrecognisable.

## Where data is often forgotten
- **Prompts and logs**: people type in card numbers. Mask them, shorten retention, restrict readers.
- **Embeddings**: content can partly be reconstructed.
- **Copies**: notebooks, backups, test sets
- **Shared vector stores**: technically separate tenants

## Before training
Find and remove personal data and secrets **first**. Getting data out of a trained model is hard.

## Exam traps
- Encryption in use doesn't protect against prompt injection.
- Labels enforce nothing. They allow rules to be enforced.
- Synthetic data can still reveal real records or amplify bias.

## Recap
- What isn't there can't leak.
- Pseudonymous isn't anonymous.
- Logs are sensitive data.
