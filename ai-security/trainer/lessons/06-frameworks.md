# The threat lists you need to know

**Why it matters:** SecAI+ and EXIN ask for these frameworks by name, and they save you from starting with an empty page.

## Who offers what
| Source | What it is |
|---|---|
| **MITRE ATLAS** | Tactics and techniques of attackers against AI, modelled on ATT&CK |
| **OWASP Top 10 for LLM Applications** | The main risks of LLM applications (2026 edition, before that 2025) |
| **OWASP Top 10 for Agentic Applications** | Risks of agents, ASI01 to ASI10 (2026) |
| **OWASP AI Exchange** | Threats and controls for all AI. The basis of EXIN's AISP |
| **MIT AI Risk Repository** | A database of AI risks, far beyond security |
| **NIST AI 100-2** | Terms for attacks and defences in machine learning |
| **CSA MAESTRO** | Threat modelling for agents in seven layers |

## OWASP LLM Top 10: 2026 and 2025
| 2026 | Risk | 2025 |
|---|---|---|
| LLM01 | **Prompt Injection** | LLM01 |
| LLM02 | **Sensitive Information Disclosure** | LLM02 |
| LLM03 | **Excessive Agency** | LLM06 |
| LLM04 | **Supply Chain** | LLM03 |
| LLM05 | **Data and Model Poisoning** | LLM04 |
| LLM06 | **Unbounded Consumption** | LLM10 |
| LLM07 | **Misinformation** | LLM09 |
| LLM08 | **Hidden Context Exposure** | LLM07 *System Prompt Leakage* |
| LLM09 | **Vector and Embedding Weaknesses** | LLM08 |
| LLM10 | **Improper Output Handling** | LLM05 |

**Changed in 2026:** new order, and "System Prompt Leakage" became the broader **Hidden Context Exposure**. Your exam may still use the 2025 list, so learn the **names** first and look at the year next to a number.

## G.U.A.R.D
The AI Exchange's five steps for an organisation: **Govern, Understand, Adapt, Reduce, Demonstrate**. "Adapt" means extending your existing security practice, and "Reduce" means limiting data and the model's possible impact.

## Exam traps
- ATLAS describes how attackers work. The OWASP lists rank risks.
- Older material has older names: "Insecure Output Handling" is today's Improper Output Handling, and "Model Denial of Service" is now part of Unbounded Consumption.
- The MIT repository isn't a list of software vulnerabilities.

## Recap
- Attacker's view: ATLAS.
- Application's view: OWASP.
- Organisation's view: GUARD.
