# What AI is, in security terms

**Why it matters:** every exam starts here, and you can't protect a system when you don't know where its answers come from.

<div class="dia"><svg viewBox="0 0 640 136" role="img" aria-label="Data (examples) → Training (finds patterns) → Model (weights) → Inference (new input) → Output (a guess)"><rect class="b" x="10" y="20" width="108" height="60" rx="5"/><text x="64" y="46" text-anchor="middle">Data</text><text class="m" x="64" y="66" text-anchor="middle" font-size="12">examples</text><path class="ln" d="M118 50h20"/><rect class="b" x="138" y="20" width="108" height="60" rx="5"/><text x="192" y="46" text-anchor="middle">Training</text><text class="m" x="192" y="66" text-anchor="middle" font-size="12">finds patterns</text><path class="ln" d="M246 50h20"/><rect class="y" x="266" y="20" width="108" height="60" rx="5"/><text class="ty" x="320" y="46" text-anchor="middle">Model</text><text class="ty" x="320" y="66" text-anchor="middle" font-size="12">weights</text><path class="ln" d="M374 50h20"/><rect class="b" x="394" y="20" width="108" height="60" rx="5"/><text x="448" y="46" text-anchor="middle">Inference</text><text class="m" x="448" y="66" text-anchor="middle" font-size="12">new input</text><path class="ln" d="M502 50h20"/><rect class="o" x="522" y="20" width="108" height="60" rx="5"/><text x="576" y="46" text-anchor="middle">Output</text><text x="576" y="66" text-anchor="middle" font-size="12">a guess</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">The model stores patterns as numbers (weights). Its output is a prediction, not a</text><text class="m" x="320" y="126" text-anchor="middle" font-size="13">looked-up fact.</text></svg></div>

## Three ways to learn
| Type | Learns from | Security example |
|---|---|---|
| **Supervised** | Labelled examples | Phishing or legitimate? |
| **Unsupervised** | Data without labels | Unusual logins |
| **Reinforcement** | Rewards and penalties | Adapting a defence to its effect |

## Terms that come up
- **Transformer**: the architecture behind large language models. Its **attention** weighs how relevant tokens are to each other.
- **LLM / SLM**: large and small language models. An SLM can run locally for a narrow task.
- **GAN**: a **generator** creates fakes, a **discriminator** tries to spot them, and both improve.
- **NLP**: processing human language, such as extracting facts from a threat report.

## Why answers vary
An LLM picks the next token from a **probability distribution**. So the same prompt can give different answers. One refusal in a test proves little: repeat the test.

## Hallucinations
A model can state something false with full confidence, and **no attacker is needed**. A low temperature reduces variety, not errors.

## Exam traps
- Unsupervised learning finds *groups*, and doesn't know which one is malicious.
- Distillation (a large model teaches a small one) isn't a GAN.
- Small models are open to the same attacks as large ones.

## Recap
- Labels: supervised. No labels: unsupervised. Rewards: reinforcement.
- Output is a probable guess.
- Test security repeatedly, not once.
