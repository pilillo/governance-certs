# What a high-risk system must be able to do (Articles 8–15)

**Why it matters:** this is the technical heart of the Act, and the biggest block in the PECB exam.

## Seven requirements
| Article | Requirement | Remember |
|---|---|---|
| 9 | Risk management | Continuous, **entire lifecycle** |
| 10 | Data governance | Relevant, representative, *to the best extent possible* free of errors |
| 11 | Technical documentation | **Before** market launch, kept up to date |
| 12 | Record-keeping | Automatic **logs** over the lifetime |
| 13 | Information for deployers | Instructions for use |
| 14 | Human oversight | Understand, override, stop |
| 15 | Accuracy, robustness, cybersecurity | Accuracy **declared** in the instructions |

## Risk management in the right order
1. **Eliminate or reduce** by design
2. **Mitigate** what remains
3. **Inform**, and train where appropriate

It looks at the intended purpose **and** reasonably foreseeable misuse. Testing uses metrics and thresholds **defined beforehand**. Pay special attention to minors and vulnerable groups.

## Data
Data must suit the **geographical, contextual, behavioural or functional setting** of use. Providers examine data for bias and take measures against it.

**Changed in 2026:** the exception for using special categories of personal data to correct bias moved from Article 10(5) to **Article 4a**. It is still for strictly necessary cases with strict safeguards, and now covers other systems and deployers too.

## Human oversight
Overseers must be able to understand limits, spot anomalies, interpret outputs, **ignore or reverse** them, and **stop** the system. They must be aware of **automation bias**. Remote biometric identification needs confirmation by **at least two** competent people, with exceptions for law enforcement and borders.

## AI-specific attacks (Article 15)
- **Data poisoning**: manipulated training data
- **Model poisoning**: manipulated pre-trained components
- **Adversarial examples, model evasion**: inputs designed to cause errors
- **Feedback loops**: biased outputs become new inputs in systems that keep learning

## Exam traps
- Data needn't be perfect, but carelessness isn't allowed either.
- Instructions for use are for **deployers**, technical documentation for **authorities**.
- A warning doesn't replace a safer design.

## Recap
- Risk management never ends.
- Documentation before launch, logs during operation.
- Oversight only works if people may and can intervene.
