# Security review

**Role:** Security reviewer · **Mode:** Delegate (fresh eyes) · **Use when:** Focused: sensitive tasks. Full: release gate
**Inputs:** `docs/design.md` (threat model, controls), changed files (focused) or the codebase (full), `audit` and secret-scan output
**Output:** Focused: STATUS log line(s). Full: `docs/reports/R<n>-security.md` (`templates/reports/security.md`)

## Instructions

Assume there are mistakes. **Don't change code.** Report them.
1. **Scans:** secret scan, dependency audit, SAST. List every critical or high result.
2. **Threat model:** for each threat, check that its control exists **and works** (read the code, and try it where you can).
3. **Checklist** (the parts that apply):
   - **Access:** bind address and exposure, CORS, authentication where needed, no cross-user data access
   - **Input:** every entry point validated; no string-built queries or commands; uploads restricted
   - **Secrets:** none in code, logs, the client bundle, git history or error messages
   - **Data:** minimized, not logged, backed up, deletable
   - **Dependencies:** needed, maintained, no known critical or high vulnerabilities, licenses OK
   - **Web:** headers, no unsafe HTML, CSRF protection if using cookies, safe redirects
   - **AI:**
     - injected content can't trigger unapproved actions
     - a fixed tool list with validated inputs
     - outside actions need approval
     - jobs can't take outside actions
     - no secrets in prompts
     - minimal data sent to the provider
     - AI output escaped before use
     - cost limits
   - **Operations:** errors don't leak internals, rate limits if public, safe defaults
4. For each finding: severity, file and line, how it could be exploited (in plain words), and the fix. Put a verdict at the top.

**Focused mode:** only the changed files and their threats. A critical or high finding blocks the commit.

**Strict tier:** Go through the checklist line by line, writing OK, ISSUE or N/A for each line.

**Expert tier:** Also look for logic flaws and abuse cases that aren't in the threat model, and propose threat model updates.
