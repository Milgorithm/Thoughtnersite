# Thoughtner website: handoff

Version 1.10 · January 1, 2027 (v1.10: site v0.32, see section 7b; v1.9: the Ideation Pad agent Humi is renamed Platho on every page, Quintin, December 31, 12:54 PM; `public/assets/img/checkout-humi.png` keeps its name, nothing in the site refers to it; v1.8 December 20; earlier versions are in the history) · Built with Claude for Quintin Lee.

For the next agent working on thoughtner.com. It overlaps `README.md`: the README says what the site is and how it is laid out; this file adds Quintin's rules, the current state, and what is open. It replaces nothing. It sits in the repository root and is not published (Netlify serves `public/` only).

## 1. Where things stand

- Live: https://thoughtner.com, site v0.32, 19 pages. Repository `Milgorithm/Thoughtnersite`, branch `main`. Netlify publishes `public/` from `main` with no build step.
- **Sales are open.** The Pricing page's button goes to a live Stripe checkout for founding seats (section 6). Treat every change to Pricing, Terms and Privacy as a change to a page people buy from.
- The app is a separate project (`Milgorithm/Augmentee`). Nothing here touches it. Never change the app or its files from website work.

## 2. Quintin's rules for the site

His words, from the brief that started this work:

- "Describe only what is built. Check HANDOFF.md before claiming any capability, and tell me when a claim is ahead of the product." (`HANDOFF.md` is the app's, in the app repository.)
- "No invented numbers, customers, testimonials or results."
- "Match the app's brand, with dark and light versions."
- "Show me a sample image before writing code, at phone, tablet and desktop width."
- "MILGO and Milgorithm business material stay out unless I say otherwise."
- "My working rules in NEXT-CHAT.md apply to the website too."

Rules that have come up since, also his:

- Publish only on his word. He gave permission to publish through the Git repository in the Milgorithm account. Never use a Netlify connector's deploy action: it would publish to the wrong project.
- Never enter keys, tokens or passwords anywhere. He enters secrets. The bot-protection private key lives only as a Netlify environment variable and must never be written into a file or repeated.
- Sign-ins and permission pop-ups are his. Never sign out of his sessions.
- Never overwrite a version. Raise the version number in `README.md` and keep a copy of the old one.
- Vendor names never reach a reader. Advertise capabilities, by what they do. His words: "We advertise capabiltiies only". Social network names are fine: they are what is searched, not who supplies it.
- "You can be specific while being general." His example: "over a billion data points".
- Thoughtner is a "research platform", not an "app".
- Every inquiry address on the site is beta@thoughtner.com.
- Every early-access, list and beta button leads to the Pricing page.
- The Privacy page describes outside services by role, never by name.
- He dislikes open questions. Give him options to pick from, lead with the point, and push back with evidence. He tweaks as he goes: show each visible change at all three widths.
- Tax and legal points are recorded as questions for his accountant or attorney, without repeated disclaimers.

## 3. How the site is built

- Plain HTML, CSS and JavaScript. No framework.
- `src/<page>.html` holds each page's body. `build.py` wraps it with the shared head, header and footer and writes `public/<page>.html`. Run `python3 build.py` after every change to `src/` or `build.py`.
- Pages and their titles are listed in `PAGES` in `build.py`. The footer's link list is built there too.
- `public/assets/site.css` is one file. New styles are appended at the end with a comment. **Check that a class name is free before adding it.** Names already taken that caused trouble: `.fp`, `.gates`, `.gate`, `.rm`, `.rdm`, `.plan`, `.pc`.
- Brand: violet `#7c3aed`, `#a78bfa`, `#c4b5fd`. Colours come from CSS variables (`--white`, `--text`, `--muted`, `--line`, `--card`, `--eye`), which switch with the theme. The theme is stored in the browser under `thoughtner-site:theme`.
- Motion: elements with `.rv` or `.io` are revealed on scroll and receive `.in`.
- Outside scripts (analytics and bot protection) load from `src/_head.html`. A Netlify edge function in `netlify/edge-functions/` checks each page request on the server.
- The early-access form is a Netlify form named `early-access`. It now lives on the Pricing page only (`#early-access`). It has never been tested on the live site.

## 4. Checking and publishing

Check before every publish:

1. `cd public && python3 -m http.server 8765` in one shell.
2. `python3 tools/check.py` for every page, or `python3 tools/check.py pricing terms` for some. It needs Playwright and Chrome, and must print `problems: 0`.
3. Look at the captures yourself. Lazy images load only after scrolling: the script scrolls first.
4. Stop the server by its process id.

Publish: commit to `main` and push. Netlify picks it up in about a minute. Then confirm on the live site that each changed page returns 200 and carries the new text. Netlify rewrites page links to short addresses (`/pricing`), which is expected.

## 5. The pages

Home, How it works, Thoughtner vs. agent, Philosophy, Features, The walls, Institutional partnerships (hub, education, companies, public agencies), Originality Optical (coming soon), Self-hosting, Why pay more for less?, Roadmap, Pricing, Terms of use, Privacy.

- Screens of the real app are in `public/assets/img/app/`. The gate screens were captured from the main app on December 18. On Pricing, the first tablet holds Quintin's own screenshot of the beta workspace, and the second a capture of the Social research card from the main app.
- Pricing says: $399 a month locked for 50 founding members, $499 after; one payment, then nothing charged until the full beta opens; a prototype within 7 days of payment; the desktop edition's initial fee waived; the S3T newsletter (Systems 3 Thinking).

## 6. Stripe

- Account: Milgorithm Technologies, live mode. Other products on the account belong to other work and must not be touched.
- Product `prod_VppoulRg4bUBTj`. One-time $399 price `price_1UoA8WHsbAXV5Uar3X6kFXWk`. Monthly $399 price `price_1UoA8XHsbAXV5UarFtUrkbg0` (for billing from the Beta release; nobody is on it).
- Checkout link `plink_1UoAETHsbAXV5UarMEWV8nWW`, capped at 50 payments, with Quintin as the seller (the account's Managed Payments default is switched off for this link only). No sales tax is collected: a question for his accountant.
- Branding: the Stripe account's colours are Thoughtner's (`#4c1d95`, `#7c3aed`) and checkout has a dark background (`#0c0a10`) so the transparent white logo he chose shows. The product image is that logo, `public/assets/img/thoughtner-logo-on-dark.png`: do not move or rename the file. Branding is account-wide, so it also shows on the account's other products. The account icon must be uploaded in the Stripe dashboard.
- Customer portal: configuration `bpc_1UoCJIHsbAXV5UarWO5HhVLL`, "Thoughtner members", the account's default. Members can update their payment method, see invoices and cancel at the end of the period. Nothing on the site links to it yet.
- Charging anyone, refunding anyone, or starting monthly billing happens only on his word.

## 7. Open visual items

He has "minor visual issues" with the current site that he has not listed yet. Ask him for them first. Known ones:

1. **The two tablet screens on Pricing do not match.** The first shows the whole beta workspace; the second shows a card only. He wants both to show the whole workspace, captured fresh so each section is complete. The beta workspace's code is not in either repository yet, so it cannot be run and captured: it needs his capture, or the code pushed.
2. The first tablet's image has a mouse cursor on the map, and the app's footer line overlaps the bottom of the analysis card.
3. On phones the tablets show the desktop image shrunk. Phone-width captures would read better.
4. Done in v0.28: the footer is a brand block and four columns (`FOOT` in `build.py`), with the wordmark in a band of its own. He asked to keep every link, so "Early access" is the button and "Pricing" a column link.
5. Home marks Thought Credits "in development"; the Roadmap marks them "next".
6. Pricing says "No agents in it yet" beside a screen that shows "Automated analysis".
7. The Roadmap does not mention the prototype or the founding-member benefits.

## 7a. What v0.30 changed (published December 20, 2026)

Published on his word (10:45 AM), together with the Stripe checkout wording. The branch `draft-v0.30` was merged by fast-forward and can be ignored. v0.30 holds:

- Home: "Already built. Held to standard" with two real screens captured from the app's `thoughtner-beta` branch (Impediments to thought, User Generated Knowledge).
- Home and The walls: his December 20 rule that Rede can read Ideation Pad files once they pass the Sanitation Station (the Pad itself stays unseen). Marked "designed, not built": the app still blocks Rede from every Pad file. Open: on passing the station or only after Keep; whether Feed Notes follow the same rule.
- Institutional partnerships, reworked on his word (December 20, 10:11 AM: "still looking for partnership we just refined from who"): four example institutions in a 2x2 grid, each card linking to its page. Public agencies became `partnerships-think-tanks`, companies became `partnerships-consulting`, education became `partnerships-research` (students became researchers; the university-policy claim was dropped, not re-researched), and `partnerships-journalism` is new, on the think tanks layout. The old three addresses redirect in `netlify.toml`. Footer: Think tanks, Journalism, Research, Consulting.
- Institutional seats block, one source (`SEATS` in `build.py`, placed wherever a page body holds `<!--seats-->`): the shared pool of 50 founding seats and 100 max, $399 a month per seat in the first 50 and $499 after (his ruling, 10:11 AM), up to 5 seats per institution in the first 50 and 10 at 100. Marked "not built": checkout sells one seat at a time. Open: the cap does not limit institutions as a group; Terms cover single seats only (attorney); how often a seat may be reassigned.
- Journalism page: the confidential-sources caution is his wording (10:23 AM), with one correction: he wrote that notes stay off until Database is switched on, but the app's record has Database on by default, so the page says saved work is on until switched off. He approved the "reporting / repeating" hook and the dropped university-policy claim.
- Pricing (his "Edit 18"): the right card reads "[ seats 51–100 ]"; the line under the cards credits the payment as Month 1, names March 1, 2027 as the beta target and March 31, 2027 as a refund backstop; a "Ledger of Opening" receipt (`#ledger-of-opening`, rows open a note) carries the dated milestones; the seats block shows parity pricing and reassignment up to once a quarter; an "own workspace, own database" block sits under "What comes with the seat".
- Pricing (his "Edit 19"): "[02] A founding seat" now lists only what the first 50 get (price lock, the open-ended beta, input on what opens next, the desktop fee waiver), followed by "What every seat includes" (three cards). The prototype within 7 days is gone from Pricing; the newsletter moved to the Roadmap as a planned item. Checked in Stripe on December 20: the checkout link has no completed payments, so no buyer holds the old offer. The Terms still describe the prototype and time refunds from it.
- His rulings, December 20 (10:35 AM message and an answer card): the March 1, 2027 target is public; refunds are "available on request", never worded as automatic or mandated; a full refund any time before the beta opens for the member, including if it is still not open on March 31, 2027; no refund once it opens (cancelling stops future charges); the $399 is one payment, not a monthly charge before the beta, and covers the first month; initial domains are not named ("Domain 1" stays unnamed); partnerships are called "Thoughtnerships" in visible copy (file names and addresses keep `partnerships`); the founder-background line is left out.
- Terms section 4 rewritten to those rulings (the prototype and the stepped refunds are gone; "When the beta opens" added) and the in-force date set to December 20, 2026, the day it was published. The Roadmap's "No dates" section became "One date. On purpose." pointing to the ledger.
- Stripe checkout link updated on his word at publishing (December 20, 10:45 AM): the text above the pay button, the required consent box and the confirmation message now match Terms section 4 (no prototype; first month covered from the beta opening; monthly billing after that month; refund on request until the beta opens). Product, prices, cap and seller setting unchanged.
- His rulings, December 20, 10:50 AM: gates can be skipped for a tax ("Why pay more for less?" changed from "Gates you cannot skip"); freed seats go to the early-access list in the order people joined (Terms section 3 changed from "in any order"); he has no attorney, so the Terms stand on his own rulings: stop listing attorney questions as open items.
- Context from him, not for the site (December 20, 10:59 and 11:00 AM): "domains" on the site are the source categories offered in the Runtime Execution Agreement's "Where should the sources come from?" question; never list which open first. Enforcing thought is also how he controls bandwidth: where others measure requests per second, he thinks in "TPS", with the forcing of thought steadying how many API calls run at once.
- His ruling, December 20, 12:37 PM: the Thoughtner folder moved out of Milgorithm to `C:\Users\quint\Desktop\Thoughtner` (this site's copy is `Website\Thoughtnersite`, its zips `Website\Archive`). All handoffs are there: the platform's `Thoughtner Handoff v1.3.md` (older versions in `Archive`), the app repo's `Handoffs\Thoughtner Platform Handoff v2.60.md` and `Next Chat v2.60.md`, `Thoughtner Pause Notes v1.0.md`, and this file.
- His ruling, December 20, 12:32 PM: social research is one of the domains being paused, so the Pricing Thought Table screen is now the actual Entity search: companies card, captured from the beta branch's Thought Table (sample data). The Social research images are archived on his PC. Other social mentions (the Pricing "Social Research" capability card; "social" in the Thought Table descriptions on Home, Features and Walls) are unchanged until he says.
- His note, December 20, 12:30 PM: the March 1, 2027 target stays; he is pausing all development until then and will move the date if the work isn't ready. The Stripe checkout link is turned off (inactive message: "The founding pre-sale is coming soon. Join the early-access list at thoughtner.com."). Turn it back on, or make a new one under the Indiana LLC's account, only on his word.
- His ruling, December 20, 12:24 PM: founding-seat payments are on hold until the Indiana LLC exists, so the site lists the pre-sale as coming soon. The $399 card shows "Pre-sale coming soon" (a pulsing dot and a sheen on "coming soon") and the 50-seat grid runs a diagonal wave instead of a live count; the header button reads "Pre-sale soon"; the ledger's Now row is "Pre-sale · Coming soon · SOON"; the bottom block's button joins the early-access list. Reduced motion stops all three animations. The live-count script and both functions stay in place for when checkout returns. The checkout-open version of the Pricing source is archived on his PC.
- His ruling, December 20, 12:18 PM: Milgorithm comes off the Thoughtner site and Stripe; he plans to incorporate Thoughtner as its own LLC in Indiana. Terms [1] now reads "Thoughtner is operated by Quintin Lee until its incorporation as a limited liability company in the State of Indiana is finalized." The footer's "A Milgorithm Technologies platform" and the seat email's "Operated by Milgorithm Technologies LLC" are gone. The new-seat note moves from quintin@milgorithm.com to quintin@thoughtner.com once that mailbox exists. Open for his attorney or accountant: payments still settle to the Stripe account whose legal entity is Milgorithm Technologies LLC (Virginia) until the Indiana LLC has its own account; how existing founding seats and saved payment methods move to the new entity.
- His ruling, December 20, 11:59 AM: checkout takes card and US bank account only. Bank payments clear days later, so the webhook also listens for `checkout.session.async_payment_succeeded`, and the email function sends when either event arrives paid. The checkout's consent and confirmation texts now name beta@thoughtner.com. v0.31 was published at 11:55 AM on his word.
- His ruling, December 20, 11:49 AM: every inquiry address on the site is beta@thoughtner.com (previously beta@thoughtner.ai), the seat email's Reply-To included. MailKite forwards all @thoughtner.com mail; he is setting up quintin@thoughtner.com as a MailKite mailbox to receive it.
- His rulings, December 20, 11:18–11:32 AM:
  - The Research page's Deep Research screen uses a university AI policy question (time matters: a policy can change from one year to the next). The old thesis captures are archived on his PC.
  - Checkout also appears in the $399 founding card on Pricing; the header button reads "Take a seat" and goes to `pricing.html#take-a-seat` (the block with the button and the Terms line).
  - After each founding-seat payment, MailKite sends two emails through `netlify/functions/seat-checkout.mjs` (address `/api/stripe-seat`, Stripe event `checkout.session.completed` on the founding link only): the buyer's "Your founding seat is held" from beta@thoughtner.com with replies to beta@thoughtner.com, and a new-seat note to quintin@milgorithm.com. Wording comes only from the Terms.
  - A live "0 / 50 founding seats taken" grid sits in the founding card, fed by `netlify/functions/seat-count.mjs` (`/api/seats.json`): paid checkouts on the founding link, less fully refunded ones. If the count can't be read, the card says so instead of showing a number.
  - Environment variables, added by him in Netlify and never committed: MAILKITE_API_KEY, STRIPE_WEBHOOK_SECRET, STRIPE_READ_KEY (restricted: read Checkout Sessions, Payment Intents, Charges).
  - The checkout page's round icon is the Milgorithm Technologies M mark (`Milgorithm Technologies checkout icon 512.png` in his Website folder); the payment connector cannot upload files, so he sets it in the processor's branding settings.
- His ruling, December 20, 11:12 AM: no "Domain 1" anywhere; it is simply "the beta". (The phrase came from his pricing briefs, Edits 18 and 19.) Domains still open one at a time after the beta, unnamed.
- His rule, December 20, 11:07 AM: the first word of every sentence or standalone statement is capitalized, labels and status stamps included ("[ Built ]", "The agreement · Deep Research only"), with feature names in full ("Rabbit Hole"). The wordmark and the T[n] mark keep their lowercase. `tools/capfirst.py FILE...` lists any lowercase start; run it on `public/*.html` before publishing and expect "changes: 0".
- His note, 11:09 AM: the Runtime Execution Agreement covers more than one screen shows. Its descriptions say so ("among other things") and name the request in his words, the scope, the sources, what evidence can answer against what needs judgment, the lock and the sealed record.
- His ruling, December 20, 10:57 AM: the Runtime Execution Agreement (Deep Research's scope step) is not a gate and is never skipped; it is a governed step that makes sure the Thinker and the Thoughtner mean the same thing. Deep Research returns a report and nothing in it is locked or gated. The Generate Gate is the gate that leads to drafts and products; its UI is done but its logic is still being tightened, so no screenshot of it goes on the site. v0.31: a third built screen on Home (the agreement, captured from the app's working branch December 20), the Think tanks and Research pages reworded, the Generate Gate screenshot removed from Research.
- Still open (superseded by the line above where they conflict): Terms do not cover institutional seats (holding, naming, reassigning); Home says freed seats go "in order" while Terms section 3 says "in any order"; "Why pay more for less?" still says "Gates you cannot skip" while Home sells a paid skip. For his attorney: the new section 4.
- His brief asked to state that the UI and agents are built. Status labels were NOT loosened: sign-in, Thought Credits, paid skips and live sources are not built, and Rede cannot call a research tool yet. The ledger's first line says screens, gates and the agents' rules are built, on sample data. The brief's "GUARANTEE" stamp reads "REFUND" (his earlier rule against guarantee wording). The workspace block leaves out the brief's field-level switches and cell-by-cell history, which could not be confirmed.
- Held out: his brief's line that the four fields reflect the founder's background. His record shows no journalism. Add it, and its link to the founder page, once he confirms the wording.
- New page `founder.html` (About the founder, footer, Company column), on the layout of the founder block of his research site, in Thoughtner's colours. Photo: `public/assets/img/quintin-lee.webp`, from his cut-out original. The Service line reads "A career in Army Intelligence and Information Operations": his wording, given December 20, 2026 at 10:07 AM after the conflict with his earlier rule on public copy was raised. The brief's further phrase about leading an organization inside a named kind of Army unit stays out unless he asks for it. The bio paragraph matches it, on his word at 10:10 AM: "his U.S. Army career in intelligence and information operations".
- A subtle purple glow on hover for card surfaces site-wide (pointer devices only).

## 7b. What v0.32 changed (January 1, 2027)

- His ruling, January 1, 2027, 1:34 PM: the consultants the site is for are management consultants at firms, not solo practitioners. The Consulting page's label and browser title, and the partnerships card link, now say "management consultants". No firm is named on the site. The footer link and the address stay "Consulting" and `partnerships-consulting`.
- His rule, January 1, 2027, 1:26 and 1:29 PM: copy aimed at every reader is domain agnostic ("we market to thinkers not individual domains"). A page tied to one field uses that field's wording, so the four Thoughtnership pages keep theirs. On his choice (January 1, 2027, 1:44 PM, published on the same answer), Home's opening line and the institutional seats block no longer name any profession: "people who have to defend their conclusions" and "a named thinker".

## 8. Open decisions, his to make

Raised with v0.29 (Home: tax-free thought vs. a taxed paid skip, the $399 seat block, Cross-check, the bike-lanes walkthrough, the Thought Table). He published knowing these were open:

- **Which gates money can skip.** Home says "eligible gates". The app's notes allow money for Deep Research runs only. "Why pay more for less?" still says "Gates you cannot skip", and Education says drafting stays locked until a student has defended a position. Align them once he decides.
- **Multiple providers per domain.** The app's tool matrix shows none for Policy and one for Academic. Home says "as it opens". Do not strengthen it until it is true.
- **The reason for the 100 cap.** Home says research quality. He earlier tied 50 seats to the database plan's 50 slots.
- **The waitlist.** Home says freed seats go "in order". Terms section 3 says access may open "in any order".
- **The word "tax".** For his accountant and attorney: calling a fee a tax, and a receipt showing "TAX $0.00", while checkout collects no sales tax.
- Not built, and marked so on Home: Thought Credits, paid skips, the Thought Table's source and framing notes.

- Settled in v0.28: refunds step down (all before the workspace is ready, 75 percent on days 1 to 14, 50 percent on days 15 to 30, none after), monthly billing starts automatically after an email at least 14 days ahead, the law is Virginia's, and Terms and Privacy are in force from December 18, 2026. No attorney has reviewed them.
- Done: checkout has a required consent box for the automatic monthly billing, and its wording matches the Terms.
- Open: the AI email, beta@thoughtner.com, on the mail service. Sending from thoughtner.com was confirmed on December 20 (a test reached quintin@milgorithm.com). A MailKite rule forwards all mail to any @thoughtner.com address to beta@thoughtner.ai; on his word it moves to quintin@thoughtner.com once that MailKite mailbox exists, with a separate rule keeping quintin@thoughtner.com's own mail in the mailbox so it cannot loop.
- Whether beta@thoughtner.ai receives mail (it is where thoughtner.com mail is forwarded today). Not confirmed.
- Whether March 1, 2027, his target for the full beta, appears anywhere public. The Roadmap says "No dates. On purpose."
- People data: his records limit it to people in public roles, pending his approval. Pricing says "who is named with it" and no more.
- Facebook and Threads: his records list them beside the six networks named on Pricing. Add them once confirmed.
- Public archive captures are blocked by the site's own bot check. Options given to him: allow the archive's crawler by name, allow it in the bot-protection dashboard, or skip.
- Whether Pricing joins the top menu. Today it is in the footer.

## 9. For his attorney and accountant

- Attorney: presale terms and the refund rule; one payment covering an open-ended wait; the 7-day promise; the price-lock wording and what ends it; what is owed if the desktop edition never ships; the "over a billion data points" line and the named networks; trademarks (Thoughtner, Rede, Platho (formerly Humi, renamed December 31, 2026), Thought Credits, S3T).
- Accountant: sales tax on founding seats; how money taken before delivery is recorded; whether a waived future fee affects that.
