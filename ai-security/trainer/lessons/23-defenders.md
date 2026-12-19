# AI as a tool for defenders

**Why it matters:** 24% of SecAI+ is about AI in security work, and most questions ask "what may be automated?"

## Where AI helps
| Task | Benefit | Watch out for |
|---|---|---|
| Alert triage, summaries | Saves time | Missed or invented details |
| **Anomaly detection** | Finds the unknown | False alarms |
| **Signature matching** | Precise for the known | Blind to the new |
| Code assistance | Speed | Insecure code, **invented packages** |
| Penetration testing | Ideas, prioritising | Scope and permission |
| Translation | Foreign reports | Technical terms |

## Automate or approve?
<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="Enrich (look up, summarise) → Suggest (rule, ticket, patch) → Act (block, switch off)"><rect class="g" x="10" y="20" width="193.333" height="60" rx="5"/><text class="ty" x="106.667" y="46" text-anchor="middle">Enrich</text><text class="ty" x="106.667" y="66" text-anchor="middle" font-size="12">look up, summarise</text><path class="ln" d="M203.333 50h20"/><rect class="y" x="223.333" y="20" width="193.333" height="60" rx="5"/><text class="ty" x="320" y="46" text-anchor="middle">Suggest</text><text class="ty" x="320" y="66" text-anchor="middle" font-size="12">rule, ticket, patch</text><path class="ln" d="M416.667 50h20"/><rect class="r" x="436.667" y="20" width="193.333" height="60" rx="5"/><text x="533.333" y="46" text-anchor="middle">Act</text><text x="533.333" y="66" text-anchor="middle" font-size="12">block, switch off</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">The harder it is to undo, the more human control is needed.</text></svg></div>

## Precision and recall
400 alarms, 4 real: precision **1%**. Whether attacks were missed (**recall**), you can't tell from this. Low precision leads to **alert fatigue**.

## AI in the pipeline
Code scan → **SCA** (third-party components) → unit and regression tests → **model tests** → release → automated **rollback**. Rollback needs measurable criteria and a stored previous version.

## Low-code and no-code
Departments build workflows in minutes, often with sensitive data. Regulate connectors, data and owners, and keep an inventory.

## Exam traps
- SCA checks dependencies, SAST your own code, DAST the running application.
- The assistant gets the **analyst's** rights, read-only.
- Accepting risks and reporting to authorities remain human tasks.

## Recap
- Enrichment yes, shutting down only with approval.
- Generated code is checked like any other.
- Test on your own past incidents first.
