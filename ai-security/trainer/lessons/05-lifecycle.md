# Security across the AI life cycle

**Why it matters:** AI projects are often insecure before the first user arrives, because real data sits in open development environments.

<div class="dia"><svg viewBox="0 0 640 136" role="img" aria-label="Plan (use, risk) → Data (source, quality) → Build (train, test) → Deploy (gate, rollback) → Operate (watch, retire)"><rect class="b" x="10" y="20" width="108" height="60" rx="5"/><text x="64" y="46" text-anchor="middle">Plan</text><text class="m" x="64" y="66" text-anchor="middle" font-size="12">use, risk</text><path class="ln" d="M118 50h20"/><rect class="b" x="138" y="20" width="108" height="60" rx="5"/><text x="192" y="46" text-anchor="middle">Data</text><text class="m" x="192" y="66" text-anchor="middle" font-size="12">source, quality</text><path class="ln" d="M246 50h20"/><rect class="y" x="266" y="20" width="108" height="60" rx="5"/><text class="ty" x="320" y="46" text-anchor="middle">Build</text><text class="ty" x="320" y="66" text-anchor="middle" font-size="12">train, test</text><path class="ln" d="M374 50h20"/><rect class="b" x="394" y="20" width="108" height="60" rx="5"/><text x="448" y="46" text-anchor="middle">Deploy</text><text class="m" x="448" y="66" text-anchor="middle" font-size="12">gate, rollback</text><path class="ln" d="M502 50h20"/><rect class="o" x="522" y="20" width="108" height="60" rx="5"/><text x="576" y="46" text-anchor="middle">Operate</text><text x="576" y="66" text-anchor="middle" font-size="12">watch, retire</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Security starts with planning and ends only when model, data and access have been</text><text class="m" x="320" y="126" text-anchor="middle" font-size="13">removed.</text></svg></div>

## What to do when
| Phase | Security tasks |
|---|---|
| **Plan** | Purpose, risks, threat model, and whether AI is needed at all |
| **Data** | Provenance, lineage, integrity, cleaning, balance, rights |
| **Build** | Protected environment, versioning, evaluation, attack tests |
| **Deploy** | Human validation, release gate, signed model, rollback |
| **Operate** | Monitoring, feedback control, incident response |
| **Retire** | Delete data, models, keys and interfaces |

## Provenance and lineage
- **Provenance**: where do the data come from?
- **Lineage**: what happened to them since?

A **hash** shows that a file is unchanged. A **signature** also shows who published it. Neither shows that the content is *good*.

## Why development is special
In normal software projects, test data will do. Data scientists often need **real data**, so notebooks need production-level protection: access control, segregation, logs, no exports.

## Feedback loops
User ratings that flow straight into training are an open door for **poisoning**. Review and sample them first.

## Exam traps
- The **AI-BOM** lists models, data sets and libraries. A model card describes one model.
- Whoever builds a model shouldn't release it alone.
- A fast way back needs versions of model, data **and** prompts.

## Recap
- Plan, build, operate and retire securely.
- Development data is real data.
- No release without a gate and a way back.
