# Profile: AI-agent app (add-on)

Combine this with another profile (usually `web-app.md`) whenever an AI model reads the owner's data, chats with them, or takes actions.

## Extra intake questions
- Which AI will power it: a service you pay for (API key), a free local model, or an agent you already run (for example a self-hosted local agent or MCP server)? Any monthly budget?
- What should the AI be able to **see**?
- What may it **do without asking**, what should it only **suggest**, and what must it **never do**?
- Should it act on a schedule (for example morning check-ins), or only when you talk to it?
- Which outside accounts or business tools should it connect to (for example Slack, Gmail, Notion, HubSpot, calendar, or n8n/Make webhooks)?

## Architecture rules
1. **The app owns the data.** The AI reaches it only through a **small, fixed list of tools** (functions) the app provides, for example via MCP or function calling. No direct database access for the model.
2. **Three kinds of tools:**
   - **Read.** No approval.
   - **Log.** Small changes the owner just asked for. Applied immediately, recorded, and undoable.
   - **Propose.** Stored as pending, shown as an **approve or decline card**, and applied only on approval.
3. **Outside actions** (send, post, buy, delete, calendar changes) are always **propose**, approved individually. A draft or preview version ships before the real action.
4. **Scheduled or unattended runs** may read, write notes and propose. They never take outside actions.
5. **Audit log:** every tool call is recorded with time, tool, summary, status and undo information.
6. **Validate every tool input** with a schema. On ambiguity, return the candidates instead of guessing.
7. **Keep the AI provider replaceable:** one small client module, with the model and endpoint in config.
8. **Prompts are files** (for example `prompts/*.md`), versioned like code.
9. **Tests use a fake AI** that returns scripted responses. Keep a short list of real example conversations as manual checks.
10. **Cost control:** log calls, and warn if usage passes a budget set in config.

## Typical release additions
- **R1 slice** includes: the AI connection, streaming replies (if chat), one read tool and one log tool, working end to end. Start with a **probe** task that confirms the AI service's API behaves as documented (streaming, tool calls, stop, approvals).
- Proposals, cards and scheduled check-ins come in the "smart" release.
- Outside actions come last, draft first.

## Done looks like
- The owner can see everything the AI did, and undo small changes.
- Nothing outside the app happens without a tap.

## Pitfalls
- Letting the AI write directly to storage. Use tools only.
- Parsing actions out of free-text replies. Use structured tool calls.
- Growing the tool list for every idea. A new tool is added only after the owner asked for something the AI couldn't do.

## Quality and security defaults (in addition to the base profile)
- **Tests:** a fake model returns scripted tool calls. Test every tool's validation, effect and undo, and that proposals don't apply until approved. Add a small **eval set**: 10-20 real example requests with the expected tool calls, re-run whenever prompts or tools change.
- **Threat model staples** (OWASP Top 10 for LLM applications, simplified):
  - **Prompt injection:** content the AI reads (emails, web pages, files) is treated as data, never as instructions. It can't trigger unapproved actions.
  - **Excessive agency:** a fixed tool list, least privilege, and approval for outside actions.
  - **Sensitive data:** minimal data sent to the model provider. No secrets in prompts.
  - **Insecure output handling:** AI output is escaped before display, and never executed or used in queries directly.
  - **Unbounded consumption:** cost and rate limits in config.
- **QA staples:** approval cards show exactly what will happen, undo works, and the AI admits when it can't do something.

## Distribution defaults
- **Personal:** runs on the owner's machine with their own model or API key.
- **Public:** state clearly what data goes to which AI provider, set usage limits per user, and handle cost (bring-your-own-key or a paid plan).
