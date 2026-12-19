# RAG, embeddings and fine-tuning

**Why it matters:** most company assistants use RAG, and it brings its own attack surface: the documents.

<div class="dia"><svg viewBox="0 0 640 136" role="img" aria-label="Question (from the user) → Search (vector store) → Documents (untrusted) → Model (adds context) → Answer (with sources)"><rect class="b" x="10" y="20" width="108" height="60" rx="5"/><text x="64" y="46" text-anchor="middle">Question</text><text class="m" x="64" y="66" text-anchor="middle" font-size="12">from the user</text><path class="ln" d="M118 50h20"/><rect class="b" x="138" y="20" width="108" height="60" rx="5"/><text x="192" y="46" text-anchor="middle">Search</text><text class="m" x="192" y="66" text-anchor="middle" font-size="12">vector store</text><path class="ln" d="M246 50h20"/><rect class="o" x="266" y="20" width="108" height="60" rx="5"/><text x="320" y="46" text-anchor="middle">Documents</text><text x="320" y="66" text-anchor="middle" font-size="12">untrusted</text><path class="ln" d="M374 50h20"/><rect class="y" x="394" y="20" width="108" height="60" rx="5"/><text class="ty" x="448" y="46" text-anchor="middle">Model</text><text class="ty" x="448" y="66" text-anchor="middle" font-size="12">adds context</text><path class="ln" d="M502 50h20"/><rect class="g" x="522" y="20" width="108" height="60" rx="5"/><text class="ty" x="576" y="46" text-anchor="middle">Answer</text><text class="ty" x="576" y="66" text-anchor="middle" font-size="12">with sources</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Every document that&#x27;s found becomes part of the prompt, including instructions hidden in</text><text class="m" x="320" y="126" text-anchor="middle" font-size="13">it.</text></svg></div>

## How it works
1. Documents are split and turned into **embeddings**: numbers that represent meaning.
2. A **vector database** stores them.
3. For each question the most similar passages are added to the prompt.

## Three typical mistakes
| Mistake | Result | Fix |
|---|---|---|
| Permissions are ignored | An intern sees salaries | Filter by the **user's rights** before the model |
| Tenants share one store | Customer A sees B's data | Strict separation for each search |
| Documents go in unchecked | Hidden text steers the model | Clean at ingestion, control the sources |

OWASP lists this as **Vector and Embedding Weaknesses**.

## RAG or fine-tuning?
- **RAG**: knowledge that changes often, with sources and access rights
- **Fine-tuning**: style, format or a special task. It changes the weights and can **weaken safety behaviour**, even with harmless data, so test again.

## Watermarks
A watermark in generated content supports the proof of where it came from. It can be damaged or missing, so "no watermark" doesn't mean "made by a person".

## Exam traps
- RAG reduces hallucinations and doesn't eliminate them.
- Embeddings aren't anonymous: content can partly be reconstructed.
- You can't attach access rights to knowledge that's in the weights.

## Recap
- Documents are input, and input is untrusted.
- Rights are checked during retrieval.
- Fine-tuning means a new security test.
