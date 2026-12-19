# Data and model poisoning

**Why it matters:** poisoning attacks the model before it goes into service, and often stays invisible in normal tests.

<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="Bad data (few examples) → Training (learns the rule) → Normal test (all fine) → Trigger (wrong answer)"><rect class="r" x="10" y="20" width="140" height="60" rx="5"/><text x="80" y="46" text-anchor="middle">Bad data</text><text x="80" y="66" text-anchor="middle" font-size="12">few examples</text><path class="ln" d="M150 50h20"/><rect class="y" x="170" y="20" width="140" height="60" rx="5"/><text class="ty" x="240" y="46" text-anchor="middle">Training</text><text class="ty" x="240" y="66" text-anchor="middle" font-size="12">learns the rule</text><path class="ln" d="M310 50h20"/><rect class="g" x="330" y="20" width="140" height="60" rx="5"/><text class="ty" x="400" y="46" text-anchor="middle">Normal test</text><text class="ty" x="400" y="66" text-anchor="middle" font-size="12">all fine</text><path class="ln" d="M470 50h20"/><rect class="r" x="490" y="20" width="140" height="60" rx="5"/><text x="560" y="46" text-anchor="middle">Trigger</text><text x="560" y="66" text-anchor="middle" font-size="12">wrong answer</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">A backdoor stays silent until its trigger appears.</text></svg></div>

## Three ways in
| Attack | What is changed | When |
|---|---|---|
| **Data poisoning** | Training, fine-tuning or embedding data | Development |
| **Direct model poisoning** | The parameters themselves | Development or **runtime** |
| **Supply-chain poisoning** | A model or data set you obtain | Before it reaches you |

Changing the documents of a RAG system at runtime is called **augmentation data manipulation**: the model stays the same.

## Effects
- **Availability**: the model gets worse in general (for instance by **label flipping**)
- **Integrity**: one specific error, or a **backdoor** with a trigger

## Signs
- Excellent overall and wrong for one class or one rare string
- Many new examples from one unknown source
- A change in behaviour after an update

## Countermeasures
1. Check provenance, use signed sources, limit write access
2. Review samples, look for outliers, filter feedback
3. Keep an **independent, protected test set**
4. Version data and models, so that you can **go back**

## Exam traps
- High accuracy doesn't rule out a backdoor.
- More training doesn't wash out poison reliably.
- Poisoning changes the model, evasion only the input.

## Recap
- Poison gets in through data, weights or suppliers.
- Backdoors need a trigger, and tests rarely contain it.
- Versioning is your way back.
