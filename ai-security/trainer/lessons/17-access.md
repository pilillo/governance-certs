# Access control for models, data and agents

**Why it matters:** many "AI incidents" are old access errors that the assistant has made visible.

## Four kinds of access
| Access to | Main question |
|---|---|
| **Model** | Who may use it, and who may change its weights? |
| **Data** | Who may read or write training and RAG data? |
| **Agents** | What may the agent do, and for whom? |
| **Network and API** | From where, with which key, and how much? |

## Permissions in RAG
<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="Intern asks (board minutes?) → Rights check (not allowed) → Search (permitted only) → Model (never sees it)"><rect class="b" x="10" y="20" width="140" height="60" rx="5"/><text x="80" y="46" text-anchor="middle">Intern asks</text><text class="m" x="80" y="66" text-anchor="middle" font-size="12">board minutes?</text><path class="ln" d="M150 50h20"/><rect class="g" x="170" y="20" width="140" height="60" rx="5"/><text class="ty" x="240" y="46" text-anchor="middle">Rights check</text><text class="ty" x="240" y="66" text-anchor="middle" font-size="12">not allowed</text><path class="ln" d="M310 50h20"/><rect class="b" x="330" y="20" width="140" height="60" rx="5"/><text x="400" y="46" text-anchor="middle">Search</text><text class="m" x="400" y="66" text-anchor="middle" font-size="12">permitted only</text><path class="ln" d="M470 50h20"/><rect class="y" x="490" y="20" width="140" height="60" rx="5"/><text class="ty" x="560" y="46" text-anchor="middle">Model</text><text class="ty" x="560" y="66" text-anchor="middle" font-size="12">never sees it</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Text that the model never gets, it can&#x27;t reveal.</text></svg></div>

Use the **asking user's rights**, not those of a powerful service account.

## Principles
- **Least privilege**: no wildcards, always an expiry date
- **Zero trust**: no implicit trust because something is "inside"
- **Separation of duties**: whoever builds a model doesn't release it alone
- **Attributes** (ABAC): purpose, classification and context refine roles
- **Just-in-time**: a token lives as long as the task

## Keys
Never in apps, notebooks, images or prompts. If a key has leaked: **revoke it first**, then search for the cause. Requests from apps go through your own backend.

## Exam traps
- Hiding something in the interface isn't access control.
- A test endpoint without a login is a production risk.
- An agent has at most the user's rights, narrowed to the task.

## Recap
- Check rights before the model.
- Own identities, short-lived keys.
- Clean up sharing settings before you introduce an assistant.
