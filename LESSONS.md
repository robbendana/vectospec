# Lessons

Pitfalls learned from real projects. Read the lines matching your profile or stack at stage 1 and stage 2. **Cap: 50 lines.** Only the `improve-system` playbook edits this file.

## Any project
- A folder may not be under git yet. Check before promising rollbacks. (git)
- Old feature JSON or data files can be empty. Check before planning a migration task. (migrations)
- Owners dictate. Expect filler and misheard words, and confirm key nouns in one line. (voice input)
- Never ask the owner to paste secrets into chat. Name the file they go in. (all)

## Web apps and PWAs
- Tailscale Serve forwards the `*.ts.net` Host header, so localhost-only Host checks return 403 on the phone. Check the `Tailscale-User-Login` header instead. (Tailscale / networking)
- iOS Web Push works only for an installed (Home Screen) PWA on iOS 16.4+. (iOS PWA)
- Semgrep doesn't run natively on Windows. Run SAST in CI. (Windows CI)
- Service workers must never cache `/api/*` responses (private data leaks between sessions). (caching)
- A laptop-hosted app needs the laptop awake. Put power settings and auto-start in the run guide. (self-hosting)

## AI-agent apps
- Probe the agent API (streaming, stop, approvals) before designing around it. Docs and the installed version can differ. (agent APIs)
- Parsing actions out of free-text replies is unreliable. Use structured tool calls with schemas. (tool calling)
- Keep chats in the agent and app data in the app. Two copies drift. (state sync)
