# Profile: landing page or small website

## Extra intake questions
- What should a visitor do (buy, sign up, contact, book)?
- Who is the visitor, and what do they need to believe to act?
- Do you have text, photos, a logo and brand colors? If not, should the AI draft them?
- Where will it live (your own domain)? Any budget for hosting?
- Any forms, email sign-ups or analytics?

## Default stack
| Part | Default |
| --- | --- |
| Site | **Astro** (static) + Tailwind CSS. For a single page, plain HTML + CSS is fine |
| Forms | A hosted form or newsletter service. No custom server |
| Hosting | A static host with a free tier (for example Netlify, Vercel or Cloudflare Pages) |
| Analytics | Privacy-friendly, optional |

## Typical structure
- Sections: hero (promise + action), problem, solution or features, proof (only real testimonials or numbers), details or pricing, FAQ, final call to action, footer.
- Content in Markdown or data files, kept separate from layout.

## Typical release shape
- **R0 Setup:** content inventory, domain and hosting decision.
- **R1 Slice:** all sections with real draft copy in a plain layout, deployed to a preview address.
- **R2 Design:** brand colors, type, images, and a mobile check (the single polish pass).
- **R3 Conversion:** form or sign-up working end to end, SEO basics (titles, descriptions, social image), analytics.
- **R4 Launch:** custom domain, final copy review, performance and accessibility check.

## Done looks like
- It loads fast on a phone.
- The form delivers to the owner.
- No placeholder text or images remain.
- The owner approved all copy.

## Pitfalls
- Fake testimonials or invented statistics. Never. Use real ones, or leave the section out.
- Designing before the copy exists. Write copy first.
- Many pages when one would do.

## Quality and security defaults
- `check`: prettier, html-validate, a link check (lychee) and gitleaks.
- `e2e`: Playwright smoke test (page loads, call-to-action works, form submits in test mode) plus axe.
- Lighthouse CI budgets: performance 90+, accessibility 95+, SEO 90+.
- **Security staples:**
  - form spam protection (the provider's captcha or honeypot)
  - no secrets in client code
  - security headers from the host
  - privacy policy if collecting emails or using analytics

## Distribution defaults
- This profile **is** distribution. The distribution playbook focuses on the audience, promise, channels, SEO basics (title, description, social image, sitemap) and launch posts.
- Launch = domain connected, form tested live, analytics verified, then announcement posts (each post is an owner-approved public action).
