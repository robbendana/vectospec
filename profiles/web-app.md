# Profile: web app

## Extra intake questions
- Only you, or other people too? Do they need accounts?
- Phone, computer or both? Should it be installable on the phone (PWA)?
- Should it work offline?
- Private on your computer, or reachable on the internet?

## Default stack
| Part | Default | Why |
| --- | --- | --- |
| Language | TypeScript | Catches mistakes early; every model knows it |
| Front end | React + Vite + Tailwind CSS + shadcn/ui components | Popular, fast, consistent look without custom design work |
| Routing and data | TanStack Router + TanStack Query | Simple, typed |
| Server | Node (LTS) + Express, run with `tsx` | Minimal and well known |
| Database | SQLite (`better-sqlite3`), one file | No server to run; easy to back up |
| Validation | zod | One schema for types and checks |
| Charts | Recharts | Default styling is fine |
| Installable on phone | `vite-plugin-pwa` | App-shell caching only |
| Tests | Node's built-in test runner (or Vitest) | No extra setup |

**Variations:**
- Needs user accounts on the internet: use a hosted database with built-in auth (for example Supabase), and deploy the front end to a static host. Decide in the design stage and record it.
- Private use on a phone: keep it local and reach it over a private network such as Tailscale (Serve, never Funnel).

## Typical structure
- 3-5 screens with bottom tabs on phone and a sidebar on computer, plus Settings.
- `server/` (api, db, lib, test) and `src/` (app shell, screens, components, lib).

## Typical release shape
- **R0 Setup.**
- **R1 Slice:** installable shell, auth (if any), database, one real feature end to end, deployed or reachable the way the owner will use it.
- **R2 Core:** the daily-use features.
- **R3 Smart and polish:** automation, AI features, charts, the single polish pass.
- **R4 Admin:** settings, backups, import and export.
- **R5 Outside actions:** email, calendar, payments (safe version first).

## Done looks like
- It runs from a written command.
- It works at phone width.
- Data survives a restart.
- A backup can be restored.

## Pitfalls
- A giant single server file. Split by feature from day one.
- Designing custom UI instead of using components. Keep to one polish pass.
- Storing derived numbers (totals, streaks) and letting them drift. Compute them from source rows.
- Exposing the dev server to the network. Bind to localhost.

## Quality and security defaults
- **Commands** (in `package.json`):
  - `check`: prettier --check, eslint (typescript-eslint and eslint-plugin-security), `tsc --noEmit`, vitest with coverage, gitleaks, size check
  - `e2e`: Playwright with @axe-core/playwright
  - `audit`: `npm audit --audit-level=high`, OSV-Scanner and Semgrep (Semgrep runs in CI on Windows)
- **Hooks:** lefthook or husky running format, lint and gitleaks before commit.
- **CI:** `templates/ci/node-check.yml`.
- **Threat model staples:**
  - network exposure (bind to localhost, private network for phone access)
  - authentication and authorization per route
  - input validation (zod)
  - XSS (no raw HTML)
  - CSRF if using cookies
  - secrets only on the server
  - the service worker never caches API responses
  - backups
- **QA staples:** 390px phone width, light and dark themes, keyboard use, axe with no serious issues, first load under 2 seconds on a phone.

## Distribution defaults
- **Personal:** an installable PWA on the owner's devices, a private network for phone access (for example Tailscale Serve, never Funnel), nightly backups, and an update guide.
- **Private group:** hosted behind login, invite-only, with a simple onboarding screen.
- **Public:** a static front end on a free-tier host plus a hosted backend and database. Landing page (combine with `landing-page.md`), privacy policy, analytics, and a feedback link in the app.
