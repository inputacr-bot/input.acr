# InputACR
Static site, no dependencies (Python 3.8+).
- Build: `python3 build.py` (set SITE_URL=https://your-domain for canonical tags and sitemap)
- Preview: `python3 -m http.server -d dist`
- Deploy free: upload `dist/` to Cloudflare Pages, Vercel or GitHub Pages. Free tiers have usage limits.
- Content and links: top of `build.py`.
Later: real content, GitHub/GitLab API, contact form backend, CMS, Next.js migration.

Platform icons: Font Awesome Free (CC BY 4.0) and Simple Icons, via react-icons.

## Contact form (needed before it can send)
1. Create a free Resend account **using input.acr@gmail.com** (without a verified domain it only delivers to the account owner). Create a sending-only API key.
2. `python3 build.py`, then from this folder: `npx wrangler pages deploy dist` (dashboard drag-and-drop skips functions).
3. In Cloudflare Pages > Settings > Variables and secrets add RESEND_API_KEY (secret) and CONTACT_TO=input.acr@gmail.com. Redeploy.
4. Send a test and check inbox and spam.
Recommended spam check: create a Turnstile widget; build with TURNSTILE_SITE_KEY and add secret TURNSTILE_SECRET.
The python preview server cannot send mail.
