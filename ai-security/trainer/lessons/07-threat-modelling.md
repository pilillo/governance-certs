# Threat modelling an AI system

**Why it matters:** "which control fits?" can only be answered when you know the assets, the data flow and the attacker.

<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="Scope (what do we build?) → Data flow (boundaries) → Threats (what goes wrong?) → Controls (what helps?) → Check (did it work?)"><rect class="b" x="10" y="20" width="108" height="60" rx="5"/><text x="64" y="46" text-anchor="middle">Scope</text><text class="m" x="64" y="66" text-anchor="middle" font-size="12">what do we build?</text><path class="ln" d="M118 50h20"/><rect class="b" x="138" y="20" width="108" height="60" rx="5"/><text x="192" y="46" text-anchor="middle">Data flow</text><text class="m" x="192" y="66" text-anchor="middle" font-size="12">boundaries</text><path class="ln" d="M246 50h20"/><rect class="o" x="266" y="20" width="108" height="60" rx="5"/><text x="320" y="46" text-anchor="middle">Threats</text><text x="320" y="66" text-anchor="middle" font-size="12">what goes wrong?</text><path class="ln" d="M374 50h20"/><rect class="y" x="394" y="20" width="108" height="60" rx="5"/><text class="ty" x="448" y="46" text-anchor="middle">Controls</text><text class="ty" x="448" y="66" text-anchor="middle" font-size="12">what helps?</text><path class="ln" d="M502 50h20"/><rect class="g" x="522" y="20" width="108" height="60" rx="5"/><text class="ty" x="576" y="46" text-anchor="middle">Check</text><text class="ty" x="576" y="66" text-anchor="middle" font-size="12">did it work?</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Repeat this whenever model, data, tools or rights change.</text></svg></div>

## Assets that only AI has
- Training, test and augmentation data
- **Model parameters** and configuration
- System prompts, embeddings and agent memory

## Trust boundaries
Mark every place where content crosses from an area you don't control: user input, **retrieved documents**, websites, tool results, other agents, and the **model's output**. Treat output as untrusted too.

## Who does what?
| You | Main threats | Who holds the controls |
|---|---|---|
| Use a model by API | Injection, data leaks, output handling | Model: supplier. Application: **you** |
| Host an open model | Also model leak, infrastructure | Mostly you |
| Train your own | Also poisoning, development leaks | You |

Controls you can't implement become **requirements for your supplier**, with evidence.

## STRIDE still helps
Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege. Use it for the system, and add AI lists for the model.

## Ranking
Risk combines **likelihood and impact**. Rare but severe harm to people can rank above a frequent nuisance.

## Exam traps
- A ready-made model removes training threats from your list, not from the world: ask the supplier.
- JavaScript from a chatbot running in the browser: **improper output handling**.
- An exploding cloud bill: **unbounded consumption**.

## Recap
- Assets, flow, threats, controls, check.
- Model output crosses a boundary too.
- New tool for the agent? New threat model.
