# Seven layers against prompt injection

**Why it matters:** exam questions like to ask which measure helps *after* an injection has succeeded.

## The layers of the OWASP AI Exchange
| Layer | Question it answers |
|---|---|
| 1. **Model alignment** | Was the model trained to resist? |
| 2. **Prompt injection I/O handling** | Is input and output cleaned and checked? |
| 3. **Human oversight** | Does a person approve critical steps? |
| 4. **Automated oversight** | Does a system detect unusual behaviour? |
| 5. **User-based least privilege** | No more rights than the **user** has |
| 6. **Intent-based least privilege** | No more rights than the **task** needs |
| 7. **Just-in-time authorization** | Rights only at the moment they're needed |

Layers 1 and 2 try to prevent the attack. **Layers 3 to 7 limit the harm**: blast radius control. No layer is enough by itself.

## Example: email summariser
The user may read and send mail (layer 5). The task is only to summarise, so the assistant gets **no right to send** (layer 6). A hidden "forward everything" then comes to nothing.

## Oversight that works
- Only for critical or irreversible steps, or people click "yes" without thinking (**approval fatigue**)
- Show the **real action**, not the assistant's summary of it
- Enforce it in the application, not in the prompt

## System prompt leaked?
OWASP calls this **Hidden Context Exposure** (2025: System Prompt Leakage). How severe it is depends on what's in there: secrets in the prompt, or rights that depend on it, are the real problem.

## Exam traps
- User-based and intent-based least privilege are two different layers.
- Alignment is the weakest thing to rely on alone.
- Test the whole application, with many variants, repeatedly.

## Recap
- Two layers prevent, five limit.
- Least harm through least privilege.
- No way out, no data leak.
