# Tools, MCP and agent identities

**Why it matters:** the Model Context Protocol is in the SecAI+ objectives, and each server you connect is new code with access to your agent.

<div class="dia"><svg viewBox="0 0 640 118" role="img" aria-label="User (gives consent) → AI app (MCP client) → MCP server (checks the token) → API or data (own token)"><rect class="b" x="10" y="20" width="140" height="60" rx="5"/><text x="80" y="46" text-anchor="middle">User</text><text class="m" x="80" y="66" text-anchor="middle" font-size="12">gives consent</text><path class="ln" d="M150 50h20"/><rect class="y" x="170" y="20" width="140" height="60" rx="5"/><text class="ty" x="240" y="46" text-anchor="middle">AI app</text><text class="ty" x="240" y="66" text-anchor="middle" font-size="12">MCP client</text><path class="ln" d="M310 50h20"/><rect class="o" x="330" y="20" width="140" height="60" rx="5"/><text x="400" y="46" text-anchor="middle">MCP server</text><text x="400" y="66" text-anchor="middle" font-size="12">checks the token</text><path class="ln" d="M470 50h20"/><rect class="b" x="490" y="20" width="140" height="60" rx="5"/><text x="560" y="46" text-anchor="middle">API or data</text><text class="m" x="560" y="66" text-anchor="middle" font-size="12">own token</text><text class="m" x="320" y="108" text-anchor="middle" font-size="13">Each link has its own token. No server passes on a token that wasn&#x27;t issued for it.</text></svg></div>

## Risks you should recognise
| Risk | What happens | Protection |
|---|---|---|
| **Token passthrough** | Server forwards a token not meant for it | **Forbidden** by the specification |
| **Confused deputy** | A privileged component acts for the wrong person | Consent for each client, check the requester |
| **Tool poisoning** | Instructions hidden in a tool's description | Approve, pin, review changes |
| **Too many scopes** | One token opens everything | Start minimal, add when needed |
| **Local server** | Runs commands on your computer | Trusted source, sandbox |

## Identities for agents
- Each agent has its **own identity**, never a shared account
- Credentials are **short-lived**, narrow and issued for the task
- No secrets in prompts or in the agent's memory
- It must stay visible **on whose behalf** the agent acts

## Invented packages
Models suggest libraries that don't exist. Attackers register those names (**slopsquatting**). Install only from an allowlist.

## Exam traps
- MCP is a connection standard, not a security product.
- A signed server can still have too many rights.
- The description of a tool is input for the model too.

## Recap
- No token passthrough.
- Know each server, pin each version.
- Short, narrow rights for each task.
