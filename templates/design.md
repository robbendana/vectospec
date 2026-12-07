# Design: <project>

## 1. Architecture

**Principle:** <one or two sentences: who owns the data, and how the parts talk>

```text
<diagram: parts, where they run, arrows, trust boundaries>
```

**Stack** (from the profile; any deviation needs a logged reason):

| Area | Choice |
| --- | --- |
| | |

**Data model:**
```text
<tables or files>
```
Computed (not stored): <...> · Money: integer cents · Dates: <helper>, time zone <...>

**Integrations:**

| Service or AI | Reads | Changes | Approval | Cost |
| --- | --- | --- | --- | --- |

**Folder layout:**
```text
```

**Commands:** `start` <...> · `check` <...> · `e2e` <...> · `audit` <...> · `build` <...> (CI-only tools: <...>)

**Risks, which become R1 probe tasks:**
1.

## 2. Testing and QA

| Layer | Covers | Tool |
| --- | --- | --- |
| Unit | | |
| Integration | | |
| End-to-end | key flows from spec.md | |

Coverage target: <80%> of <core folders> · Fakes: <...> · AI eval set: <location, number of examples>

QA checklist: devices <...> · 390px + desktop · themes · keyboard · axe: no serious issues · performance budget: <...> · network: <...>

## 3. Security

**Assets:** <...>
**Entry points:** <...>
**Trust boundaries:** <...>

| # | Threat | Control | Verified by |
| --- | --- | --- | --- |
| T1 | | | |

AI threats (if relevant): prompt injection · excessive agency · data sent to the provider · unsafe output handling · runaway cost

**Controls:** auth <...> · validation <...> · secrets <...> · dependencies (vetted, audited each release) · logging (no secrets or personal data) · backups <...> · web headers, CORS and CSRF <...> · rate limits <...>

**Privacy:**

| Data | Stored where | Kept how long | Shared with |
| --- | --- | --- | --- |

**Severity policy:** default (stages/3-build.md). Changes: <none>
