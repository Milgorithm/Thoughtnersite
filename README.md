# Thoughtner public site (thoughtner.com)

Version 0.32 (January 1, 2027: consultants named as management consultants; live once merged to `main`) · Built with Claude for Quintin Lee. The app itself lives at thoughtner.ai and is a separate project: nothing here touches it.

## What is here
- `src/` page bodies, one file per page, plus the shared head and scripts. Nineteen pages: Home, How it works, Thoughtner vs. agent, Philosophy, Features, The walls, Institutional partnerships (with pages for think tanks, journalism, research and consulting, linked from the footer; reworked in v0.30 from the earlier education, companies and public agencies pages, whose addresses redirect), Originality Optical (a coming-soon page, footer only), Self-hosting (footer only), Why pay more for less? (footer only), Roadmap (footer only), Pricing (footer only), About the founder (footer only), Terms of use, Privacy.
- `build.py` puts the shared header and footer around each body and writes `public/`. Run `python3 build.py` after any change.
- `public/` the finished site. Netlify publishes this folder (`netlify.toml`). No build step is needed on Netlify.

## Rules for anyone editing (Quintin's)
- Describe only what is built. Check the app's HANDOFF.md before claiming a capability, and tell him when a claim is ahead of the product.
- No invented numbers, customers, testimonials or results. Prices appear on Home, Institutional partnerships, Pricing and Terms only (Home and partnerships added by Quintin, December 20, 2026).
- Show him a sample image before building a new page, and every change at phone, tablet and desktop width, in dark and light.
- Never overwrite a version: raise the version number and archive the old one.
- Milgorithm business material stays out unless he says otherwise.

## Outside scripts (v0.11)
- Two scripts are in the head of every page (`src/_head.html`): analytics, and the bot-protection service's script. Both were added on Quintin's instruction on December 18, 2026.
- `netlify/edge-functions/bot-check.js` runs the bot-protection service's server-side check before each page. It needs the environment variable `CLOUDFILT_API_KEY`, which the owner enters in Netlify. The key is never written in this repository. With no key set the check is skipped.
- The Privacy page describes all of this. Change that page in the same release as any change to what the site loads or sends.

## Not done
- Terms and Privacy are in force from December 18, 2026. No attorney has reviewed them.
- The early-access form relies on Netlify Forms (Claude's choice, unconfirmed). Not tested on a live deploy.
- The intro plays on every visit to the home page. "Once per visit" is not built: he has not ruled on it.

- `WEBSITE-HANDOFF.md` rules, current state and open items for the next person or agent. `tools/check.py` the layout check run before each publish. Neither is published.
