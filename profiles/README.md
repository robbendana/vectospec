# Profiles

A profile gives sensible defaults for one kind of project: extra intake questions, default stack, typical structure, release shape, **quality and security defaults**, **distribution defaults**, and pitfalls. Pick one or two in the define stage, record them in `docs/brief.md`, and read only those.

| Profile | Use when the owner wants... |
| --- | --- |
| `web-app.md` | An app people log into or use repeatedly, with data that changes: trackers, tools, internal apps, personal apps on phone and computer |
| `dashboard.md` | Mainly viewing and understanding data: charts, numbers, reports from existing sources |
| `landing-page.md` | A website to present something: a product page, portfolio, event, small business site |
| `automation.md` | Something that runs by itself: scripts, scheduled jobs, file processing, bots, integrations between services |
| `ai-agent-app.md` | Any product where an AI model reads data, talks to the user or takes actions. **Combine it with another profile** (usually `web-app`) |
| `content-series.md` | A set of non-code deliverables: documents, slide decks, guides, social posts, course material |

If nothing fits, use the closest one, and log the deviations as decisions during the design stage.

## Why defaults matter

The owner isn't a developer. Letting each model choose its favorite tools produces a different, half-compatible stack every session. Profiles fix the stack up front with popular, stable tools that most models know well, so any model can continue the work.
