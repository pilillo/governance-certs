# Prompts, roles and templates

**Why it matters:** the prompt is the main interface of an LLM, and also its main point of attack.

<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="System prompt (role and rules) → Context (documents, history) → User prompt (the request) → Model (one token stream)"><rect class="g" x="10" y="20" width="140" height="60" rx="5"/><text class="ty" x="80" y="46" text-anchor="middle">System prompt</text><text class="ty" x="80" y="66" text-anchor="middle" font-size="12">role and rules</text><path class="ln" d="M150 50h20"/><rect class="b" x="170" y="20" width="140" height="60" rx="5"/><text x="240" y="46" text-anchor="middle">Context</text><text class="m" x="240" y="66" text-anchor="middle" font-size="12">documents, history</text><path class="ln" d="M310 50h20"/><rect class="o" x="330" y="20" width="140" height="60" rx="5"/><text x="400" y="46" text-anchor="middle">User prompt</text><text x="400" y="66" text-anchor="middle" font-size="12">the request</text><path class="ln" d="M470 50h20"/><rect class="y" x="490" y="20" width="140" height="60" rx="5"/><text class="ty" x="560" y="46" text-anchor="middle">Model</text><text class="ty" x="560" y="66" text-anchor="middle" font-size="12">one token stream</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">To the model, all of this is text in one stream. That is the root of prompt injection.</text></svg></div>

## Prompt types
| Type | Examples in the prompt |
|---|---|
| **Zero-shot** | None |
| **One-shot** | One |
| **Few-shot** (multi-shot) | Several |

None of them changes the weights. That only happens in training or fine-tuning.

## Templates
A **prompt template** is a tested, versioned frame with marked places for user input. It limits what users can change and makes results easier to test. It isn't a hard boundary.

## The system prompt isn't a vault
OWASP advises designing under the assumption that **hidden context is discoverable**. It should not be considered a secret, nor relied on alone as a security boundary.
- No passwords, keys or connection data in it
- No rules like "only admins may see this": the **application** has to enforce rights

## Settings and long conversations
- **Temperature**: how much variation is allowed. It isn't a security setting.
- Long conversations can push early rules into the background, and carry injected text along. Limit length and start fresh sessions.

## Exam traps
- "Never reveal this" in a prompt isn't protection.
- Few-shot isn't fine-tuning.
- A low temperature doesn't make answers true.

## Recap
- Everything in the prompt can leak or be overridden.
- Secrets belong in a secrets manager.
- Rights belong in the application.
