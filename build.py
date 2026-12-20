#!/usr/bin/env python3
"""Builds the Thoughtner public site: src/*.html (page bodies) -> public/*.html. Run: python3 build.py"""
import re, pathlib
ROOT = pathlib.Path(__file__).parent; SRC = ROOT / "src"; OUT = ROOT / "public"
PAGES = {  # file: (browser title, description, shown in top menu as)
    "index": ("Thoughtner | Your thought partner", "Thoughtner is a research platform that runs on your thinking. Its features are paid for in thought, so the ideas you leave with are your own.", "Home"),
    "how-it-works": ("How it works | Thoughtner", "Two partners, each keeping the other honest: how a Thinker and a Thoughtner work together.", "How it works"),
    "thoughtner-vs-agent": ("Thoughtner vs. agent | Thoughtner", "What Thoughtner gates, and what it does not do, so you can decide before you sign up.", "Thoughtner vs. agent"),
    "philosophy": ("Philosophy | Thoughtner", "Easier is everywhere. We built for rewarding.", "Philosophy"),
    "features": ("Features | Thoughtner", "What is on the Thoughtner platform, and how far along each part is.", "Features"),
    "walls": ("The walls | Thoughtner", "What the Thoughtner platform keeps its agents away from, what it collects, and how far along each protection is.", "The walls"),
    "partnerships": ("Institutional Thoughtnerships | Thoughtner", "For think tanks, newsrooms, research institutes and consultancies that want original work back: what a Thoughtnership would look like, and what the platform can show today.", None),
    "partnerships-think-tanks": ("For think tanks | Thoughtner", "For fellows and analysts whose briefs carry a signature: what Thoughtner holds them to, and where the platform stands today.", None),
    "partnerships-journalism": ("For journalism | Thoughtner", "For reporters and editors who answer for what runs: how Thoughtner keeps the judgment with the newsroom, and where the platform stands today.", None),
    "partnerships-research": ("For researchers | Thoughtner", "For institutes and labs deciding how AI fits their work: how Thoughtner makes a researcher think first, and what a reviewer can check for itself.", None),
    "partnerships-consulting": ("For consultants | Thoughtner", "For firms whose recommendations have started to read like everyone else's: a research platform that has the team take a position first.", None),
    "originality-optical": ("Originality Optical: coming soon | Thoughtner", "Coming soon: a set of questions for telling whether an AI platform adds to a person's thinking or stands in for it.", None),
    "self-hosting": ("Self-hosting | Thoughtner", "Self-hosting, the Thoughtner way: the thinking runs in your own head. The platform itself is hosted by us, with no on-premise install.", None),
    "why-pay-more-for-less": ("Why pay more for less? | Thoughtner", "Thoughtner costs more than a general assistant and does less of your work. The honest answer to why anyone would pay for that.", None),
    "roadmap": ("Roadmap | Thoughtner", "What Thoughtner has built, what comes next and what is only planned. Each item carries its real status. One date is public: the beta target, March 1, 2027.", None),
    "pricing": ("Pricing | Thoughtner", "One price and no tiers. Fifty founding seats at a locked monthly price, and what comes with a seat, each part marked with its real status.", None),
    "founder": ("About the founder | Thoughtner", "Who built Thoughtner and why: Quintin Lee, and the problem the platform grows out of.", None),
    "terms": ("Terms of use | Thoughtner", "Terms of use for the Thoughtner website.", None),
    "privacy": ("Privacy | Thoughtner", "What the Thoughtner website collects and what it does with it.", None),
}
WM = '<span class="wm" role="img" aria-label="Thoughtner"><i>Thought</i><span aria-hidden="true" style="margin:0 .04em 0 .06em">[</span><em aria-hidden="true">ner</em><span aria-hidden="true" style="margin-left:.04em">]</span></span>'
href = lambda k: "./" if k == "index" else k + ".html"
def links(cur, keys): return "".join(f'<a href="{href(k)}"{" aria-current=\"page\"" if k == cur else ""}>{PAGES[k][2] or PAGES[k][0].split(" |")[0]}</a>' for k in keys)
MENU = [k for k, v in PAGES.items() if v[2]]
def header(cur):
    ea = "pricing.html#take-a-seat"
    return f'''<header><nav class="nav" aria-label="Primary"><div class="l"><a class="mk" href="./" aria-label="Thoughtner home"><img class="dk-i" src="assets/img/thoughtner-app-icon.png" alt="" width="40" height="40"><img class="lt-i" src="assets/img/thoughtner-app-icon-purple.png" alt="" width="40" height="40"><span><span style="font-size:22px;display:block">{WM}</span><small>Your thought partner</small></span></a><div class="links">{links(cur, MENU)}</div></div>
<div style="display:flex;align-items:center"><a class="cta" href="{ea}">Take a seat</a>
<button class="tg" type="button" aria-label="Switch between dark and light"><svg class="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/></svg><svg class="moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></svg></button>
<button class="bur" type="button" aria-label="Menu" aria-expanded="false"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></nav></header>
<div class="dw" id="drawer"><div class="dw-bg"></div><div class="dw-p" role="dialog" aria-label="Menu"><button class="x" type="button" aria-label="Close menu">×</button>{links(cur, MENU)}<a class="go" href="{ea}">Take a seat</a></div></div>
'''
FOOT = (  # footer columns: heading, then (page, link text)
    ("Platform", (("how-it-works", "How it works"), ("features", "Features"), ("walls", "The walls"), ("self-hosting", "Self-hosting"), ("roadmap", "Roadmap"))),
    ("Why Thoughtner", (("thoughtner-vs-agent", "Thoughtner vs. agent"), ("philosophy", "Philosophy"), ("why-pay-more-for-less", "Why pay more for less?"), ("originality-optical", "Originality Optical: <span>coming soon</span><small>Does an AI add to your thinking, or stand in for it?</small>"))),
    ("Thoughtnerships", (("partnerships", "Institutional Thoughtnerships"), ("partnerships-think-tanks", "Think tanks"), ("partnerships-journalism", "Journalism"), ("partnerships-research", "Research"), ("partnerships-consulting", "Consulting"))),
    ("Company", (("pricing", "Pricing"), ("founder", "About the founder"), ("contact", "Contact"), ("terms", "Terms of use"), ("privacy", "Privacy"))),
)
def footer(cur):
    ea = "pricing.html"
    def item(k, lab):
        if k == "contact": return f'<li><a href="mailto:beta@thoughtner.com">{lab}</a></li>'
        here = ' aria-current="page"' if k == cur else ""
        return f'<li><a href="{href(k)}"{here}>{lab}</a></li>'
    cols = "".join(f'<div class="fcol"><h2>{h}</h2><ul>{"".join(item(k, lab) for k, lab in ls)}</ul></div>' for h, ls in FOOT)
    return f'''<footer><div class="c"><div class="ftop"><div class="fbrand">{WM}<p class="ft">Your thought partner</p><p class="duo"><i>The art of thinking.</i> <b><span aria-hidden="true">[</span>The science of AI.<span aria-hidden="true">]</span></b></p><p class="fsay">Switching the currency of AI execution from money to cognition.</p><a class="fpill" href="{ea}"><i aria-hidden="true"></i>Early access<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></a></div><nav class="fcols" aria-label="Footer">{cols}</nav></div><div class="fword" aria-hidden="true"><p><i>Thought</i><b><span>[</span>ner<span>]</span></b></p></div><div class="fbase"><span>© 2026 Thoughtner. All rights reserved.</span><span>A Milgorithm Technologies platform</span></div></div></footer>
'''
# The institutional seats block, shown on the partnerships hub and its four pages wherever a body holds <!--seats-->.
SEATS = '''<div class="rsv rv"><div><p class="eye"><b>[10%]</b> Institutional seats</p><h3>Reserve seats from the same 100-seat cap<span class="d">.</span></h3><p>Partner institutions can buy and hold seats out of the shared pool of <strong>50 founding seats, 100 max</strong>, at the rate one seat costs, with no bulk discount and no surcharge: <strong>$399 a month per seat</strong> in the first 50, and <strong>$499</strong> for seats 51 to 100. Seats can be held before they are assigned, then handed to a named fellow, reporter, researcher or consultant when the work begins.</p><p>No single organization can crowd out independent thinkers or steer the corpus.</p></div><ul><li><span>Price per seat</span><b>$399 in the first 50, $499 for seats 51 to 100</b></li><li><span>5 seats at $399</span><b>$1,995 a month</b></li><li><span>10 seats at $499</span><b>$4,990 a month</b></li><li><span>Per institution, in the first 50</span><b>Up to 5 seats</b></li><li><span>Per institution, at 100</span><b>10 max</b></li><li><span>Unassigned seats</span><b>On standby until needed</b></li><li><span>Assigned seats</span><b>One named thinker, no shared or rotating logins</b></li><li><span>Reassignment</span><b>When a fellowship ends or someone leaves, up to once a quarter</b></li><li><span>Past 100</span><b>No expansion</b></li></ul><p class="rsn">[ Reservations open ] For the beta, targeted for <a href="pricing.html#ledger-of-opening">March 1, 2027</a>: $399 a month for the first 50 seats and $499 for seats 51 to 100, the same rate for individuals and institutions, with up to 5 seats per institution in the first 50 and 10 at 100. Checkout takes one seat at a time, so to reserve several, write to <a href="mailto:beta@thoughtner.com?subject=Institutional%20seats">beta@thoughtner.com</a>.</p></div>'''
head = (SRC / "_head.html").read_text(); tail = (SRC / "_footer_scripts.html").read_text()
for key, (title, desc, _) in PAGES.items():
    h = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head)
    h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', h)
    h = h.replace('<link rel="icon"', f'<link rel="canonical" href="https://thoughtner.com/{"" if key == "index" else key}">\n<link rel="icon"')
    if key != "index": h = h.replace('d.classList.add("mo","intro-on")', 'd.classList.add("mo","go")')  # the wordmark intro plays on the home page only
    body = (SRC / f"{key}.html").read_text().replace("<!--seats-->", SEATS)
    (OUT / f"{key}.html").write_text(h + header(key) + '\n<main id="main">\n' + body + "</main>\n\n" + footer(key) + tail)
    print("built", key)
