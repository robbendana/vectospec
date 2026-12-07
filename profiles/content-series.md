# Profile: content series (documents, decks, guides, posts, course material)

Here "build" means producing a set of finished pieces. The same phases apply: scope becomes the list of pieces, the spec becomes the outline and style guide, and releases become batches.

## Extra intake questions
- Who is the audience, and what should they know, feel or do after reading?
- How many pieces, what format (document, slides, posts, PDF), and how long each?
- What sources or facts must be used? Who checks accuracy?
- Is there a brand or style to follow? Examples you like?
- Deadline and publishing place?

## Default structure (in the project folder)
```text
docs/                 the system docs (brief, spec = outline + style guide, design, distribution, plan, status)
sources/              facts, notes and references, with where each came from
drafts/               one file per piece, Markdown
final/                exported deliverables (docx, pdf, pptx, images)
style-guide.md        voice, terms, formatting, visual rules (lives in docs/spec.md, or linked from it)
```

## Rules specific to content
- **Sources first.** Every factual claim traces to `sources/`. Mark anything unverified. Never invent quotes, statistics or testimonials.
- **One template.** Every piece follows the same structure from the spec.
- **Owner review per batch,** not per sentence.

## Typical release shape
- **R0 Setup:** sources gathered, format and tools confirmed.
- **R1 Slice:** one complete piece, from outline to final format, reviewed. This locks the template and style.
- **R2-R3 Batches:** the remaining pieces in batches of 3-5, each reviewed.
- **R4 Final:** consistency pass across all pieces, export, and publishing.

## Done looks like
Every piece in `final/`, every fact sourced, and the owner has approved each batch.

## Pitfalls
- Changing the style halfway through. Lock it after R1.
- Writing everything before the owner sees one finished piece.

## Quality and security defaults
- `check`: Vale (style guide rules), cspell (spelling), a link check, and a template-structure check (every piece has the required sections).
- **Fact check:** every factual claim traces to `sources/`. The `qa` playbook runs in content mode for each batch.
- **Security and privacy:** no personal data about real people without permission, licensed images only, and no confidential source material in public pieces.

## Distribution defaults
- The distribution playbook decides where each piece is published (site, newsletter, social, course platform, print), the format per channel, the posting schedule, and how results are measured.
- Publishing each piece is an owner-approved public action.
