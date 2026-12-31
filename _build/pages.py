"""The words of temeculawineandwills.com: the seminars (dates, what to expect, topics, the place, questions, FAQ). Its sister site, wineandwillstemecula.com, has the guides."""
F = "https://www.decosimolaw.com"
B = F + "/blog/"
G = "https://wineandwillstemecula.com"
DOMAIN = "temeculawineandwills.com"
NAME = "Temecula Wine & Wills"
LOGO = "Wine &amp; Wills"
TAG = "Free seminars by DeCosimo Law"
PHOTO = "deanna-table.jpg"
FONTS = "https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600&family=Source+Serif+4:wght@400;600&display=swap"
LOOK = '--serif:"Source Serif 4",Georgia,serif;--sans:"Source Sans 3",Arial,sans-serif;--deep:#42372e;--brand:#7d5a1e;--gold:#d3a845;--focus:45% 40%'
DATES = "/#events"
NAV = [("/what-to-expect/", "What to expect"), ("/topics/", "Topics"), ("/altisima-winery/", "The winery"), ("/questions-to-bring/", "Questions to bring"), ("/faq/", "FAQ")]
FOOT = [(F + "/", "Our main website"), (F + "/events?source=temeculawineandwills", "All events"), (F + "/about-us/deanna-decosimo", "About Deanna"), (F + "/blog", "Estate planning blog"), (G + "/", "Take-home guides")]
CALL = ("Come with questions. Leave with a clear next step.", "The seminars are free, you can bring your spouse or a friend, and there’s no obligation to hire us.")

PAGES = [
dict(path="/", h1="Wine & Wills", title="Free Estate Planning Seminars in Temecula | Wine & Wills",
     desc="Free estate planning seminars at a Temecula winery with attorney Deanna DeCosimo. See the next dates, what we cover, and save your seat.",
     body=f"""
<section class="hero"><div class="say"><h1>Estate planning, over a glass of Temecula wine</h1><p>Free seminars with attorney Deanna DeCosimo. Learn how wills, trusts and probate work in California, in plain English, and ask your own questions.</p>
<div class="acts"><a class="btn" href="#events">See the next dates</a><a class="btn line" href="/what-to-expect/">What to expect</a></div></div>
<img src="/deanna-table.jpg" width="1800" height="1198" alt="Attorney Deanna DeCosimo at an outdoor table" fetchpriority="high"></section>
<section class="band soft" id="events"><div class="in"><h2>Upcoming seminars</h2><p class="lead">Seating is limited. Choose a date, and we’ll email you a confirmation.</p>{{{{events}}}}</div></section>
<section class="band"><div class="in"><h2>What the visit is like</h2>""" + "{CARDS1}" + f"""<p style="margin-top:28px"><a href="/what-to-expect/">See how a seminar goes, step by step</a></p></div></section>
<section class="band soft"><div class="in"><blockquote>“Moving from Chicago we needed an attorney practicing in California. We attended an event hosted by Deanna. Learned a lot from her presentation. We chose her to prepare our trust and wills. She was friendly, professional and thorough.”<cite>John T., Temecula</cite></blockquote></div></section>
<section class="band" id="blog"><div class="in"><h2>Read a little before you come</h2><p class="lead">Answers to common estate planning questions, from the DeCosimo Law blog.</p>""" + "{CARDS2}" + f"""<p style="margin-top:28px"><a href="{F}/blog">See all articles</a></p></div></section>"""),

dict(path="/what-to-expect/", h1="What to expect at a Wine & Wills seminar".replace("&", "&amp;"), title="What to Expect at a Wine & Wills Seminar in Temecula",
     desc="How a free Wine & Wills estate planning seminar goes: arriving, the talk, the questions, what you take home, and what happens afterward.",
     lead="It’s a small, friendly gathering, not a courtroom and not a sales pitch. Here is how it goes, from saving your seat to going home.",
     more=[(F + "/about-us/deanna-decosimo", "Meet attorney Deanna DeCosimo"), (F + "/about-us/how-we-are-different", "How our firm is different"), (B + "october-21-27-is-national-estate-planning-awareness-week-which-means-its-time-to-shed-light-on-this-often-misunderstood-and-frequently-avoided-topic-read-more", "Do I need an estate plan? 4 common myths")],
     body=f"""<h2>Before you come</h2><p>Save your seat online or call <a href="tel:+19513305369">(951) 330-5369</a>. One sign-up covers up to four people, including you. You’ll get a confirmation by email.</p>
<p>You don’t need to bring any documents. If you’d like to think ahead, our list of <a href="/questions-to-bring/">questions to bring</a> takes a few minutes.</p>
<h2>When you arrive</h2><p>Find a seat and settle in. Seminars at Altisima Winery include a complimentary wine tasting, and there are light refreshments at every seminar.</p>
<h2>The talk</h2><p>Deanna explains the basics in plain English: what an estate plan is, what a will does and doesn’t do, how a living trust works, and what probate means for a family in California. You can see <a href="/topics/">all the topics we cover</a>.</p>
<h2>Your questions</h2><p>There’s time for questions and answers. You can send Deanna a question when you sign up, too. It’s a group setting, so please keep private details, such as account numbers, for a private meeting.</p>
<h2>What you take home</h2><p>You’ll get an estate planning workbook and a checklist. Our sister site also has a short guide to <a href="{G}/after-the-seminar/">your first steps after the seminar</a>.</p>
<h2>Afterward</h2><p>Deanna stays for a while to talk. If you’d like to go further, you can plan a meeting about your own family. If not, that’s fine too. Coming to a seminar doesn’t make you a client, and there’s no obligation.</p>"""),

dict(path="/topics/", h1="What we cover", title="Estate Planning Topics We Cover | Wine & Wills Temecula",
     desc="Wills, living trusts, probate, powers of attorney, guardians, pets, business and taxes: what you’ll learn at our free Temecula seminars, with further reading.",
     lead="Every seminar covers the essentials of estate planning in California. Here is each topic in a sentence or two, with an article if you’d like to read ahead.",
     more=[(F + "/estate-planning/basics", "Estate planning basics"), (F + "/faqs", "Estate planning FAQs"), (G + "/glossary/", "Plain-English glossary")],
     body=f"""<h2>Wills, trusts and probate</h2>
<h3>What a will does</h3><p>A will says who should receive what you own and who should be in charge. It doesn’t usually keep a family out of court. <a href="{B}the-real-cost-to-your-family-of-failed-estate-planning-relying-on-a-will-alone">Is a will enough in California?</a></p>
<h3>How a living trust works</h3><p>A living trust holds property while you’re alive and passes it on under your own instructions. For what it holds, it can often avoid probate. <a href="{F}/living-trust-vs-will-california">Compare a living trust and a will</a>.</p>
<h3>What probate is</h3><p>Probate is the court process that may be needed to settle an estate. It’s public, and it takes time and money. <a href="{F}/california-probate-cost">Estimate what probate could cost on a house</a>.</p>
<h3>Trust funding</h3><p>A trust only works for what is actually in it. We explain how homes and accounts are moved in. <a href="{F}/is-your-house-in-your-trust">Is your house really in your trust?</a></p>
<h2>If you can’t speak for yourself</h2>
<h3>Powers of attorney</h3><p>This document lets a person you choose handle money matters for you. <a href="{B}a-power-of-attorney-may-not-be-what-you-think">What a power of attorney does and when it ends</a>.</p>
<h3>Health care directives</h3><p>Here you name who speaks with your doctors, and you write down the care you want. <a href="{B}will-vs-living-will-whats-the-difference-and-why-you-probably-need-both">Will or living will: what’s the difference?</a></p>
<h2>The people (and animals) you love</h2>
<h3>Minor children</h3><p>How to name guardians, both for an emergency and for the long term. <a href="{F}/estate-planning/naming-legal-guardians">Naming legal guardians</a>.</p>
<h3>Blended families</h3><p>How community property and separate property affect a spouse and children from an earlier relationship. <a href="{G}/blended-families/">Our guide for blended families</a>.</p>
<h3>Pets</h3><p>How to choose a caretaker and set money aside for a pet’s care. <a href="{B}why-your-pets-need-a-plan-too">Why pets need a plan too</a>.</p>
<h2>Homes, businesses and taxes</h2>
<h3>How you hold title</h3><p>The words on your deed can decide who gets the house. <a href="{B}how-you-hold-title-in-california-and-why-it-can-make-or-break-your-estate-plan">Your options for holding title in California</a>.</p>
<h3>Small businesses</h3><p>Who can step in, and how the business can go on. <a href="{B}business-succession-planning">Who could get into your business accounts tomorrow?</a></p>
<h3>Estate taxes</h3><p>Who needs to think about the federal estate tax, and who probably doesn’t. <a href="{B}estate-tax-exemption-2026-california">The exemption in 2026</a>.</p>"""),

dict(path="/altisima-winery/", h1="Our seminars at Altisima Winery", title="Estate Planning Seminar at Altisima Winery, Temecula",
     desc="Our Temecula estate planning seminars are held at Altisima Winery on De Portola Road. Address, directions, usual times and what’s included.",
     lead="Most of our Temecula seminars are held at Altisima Winery, in the Temecula Valley wine country.",
     more=[(F + "/events?source=temeculawineandwills", "All dates and sign-up"), (F + "/estate-planning-attorney-temecula", "Estate planning in Temecula"), (F + "/living-trust-murrieta", "Estate planning in Murrieta")],
     body="""<h2>Where it is</h2><p>Altisima Winery<br>37440 De Portola Road<br>Temecula, CA 92592</p><p><a class="btn line" href="https://www.google.com/maps/search/?api=1&amp;query=Altisima+Winery+37440+De+Portola+Rd+Temecula+CA+92592">Get directions</a></p>
<p>The date you choose may be in a private room at the winery. Please check the details of your seminar when you sign up.</p>
<h2>When we meet</h2><p>Our winery seminars are usually on a Saturday, from late morning to early afternoon.</p>{{events}}
<h2>What’s included</h2><ul><li>Free admission</li><li>A complimentary wine tasting and light refreshments</li><li>Time for your questions</li><li>An estate planning workbook and checklist to take home</li></ul>
<h2>Other places</h2><p>We’ve also held seminars at the Old Town Meeting Room in Murrieta and the La Crescenta Library. If you need an accommodation, or you have a question about the place, call us at <a href="tel:+19513305369">(951) 330-5369</a>.</p>
<p>Please don’t contact the winery to sign up. We keep the guest list.</p>"""),

dict(path="/questions-to-bring/", h1="Questions to bring to the seminar", title="Questions to Ask at an Estate Planning Seminar | Wine & Wills",
     desc="A short list of good questions to ask at an estate planning seminar: about your home, your family, an old trust, costs and what happens next.",
     lead="You don’t need to prepare. But if you have ten minutes, pick the two or three questions here that fit your life and bring them along.",
     more=[(F + "/6-mistakes-choosing-an-estate-attorney", "6 mistakes when choosing an attorney"), (F + "/do-i-need-a-will", "Do I need a will?"), (B + "why-reviewing-your-trust-regularly-isnt-optionalits-essential", "Why review a trust regularly?")],
     body=f"""<h2>If you don’t have a plan yet</h2><ul class="tick"><li>What would happen to my home if I died this year?</li><li>Who could pay my bills if I were in the hospital for a month?</li><li>Do I need a trust, or is a will enough for me?</li><li>What does planning cost, and what is included?</li></ul>
<h2>If you already have a will or trust</h2><ul class="tick"><li>How do I check that my home is really in my trust?</li><li>I’ve moved, married, divorced or refinanced. What should I update?</li><li>Are the people I named still the right ones?</li><li>Do my retirement accounts and life insurance match my plan?</li></ul>
<h2>If you have children</h2><ul class="tick"><li>Who would care for my children tonight if I couldn’t get home?</li><li>How do I name a guardian, and what does the court decide?</li><li>At what age should my children receive money?</li></ul>
<h2>If you have a blended family</h2><ul class="tick"><li>How can I care for my spouse and still leave something to my children?</li><li>What counts as community property in our marriage?</li></ul>
<h2>If you help your parents</h2><ul class="tick"><li>Which documents should they sign while they’re well?</li><li>What does a trustee do, and what if I live far away?</li></ul>
<h2>Good questions for any attorney</h2><ul class="tick"><li>Will you help me move my home and accounts into the trust?</li><li>How will my plan be kept up to date?</li><li>Who will my family call when something happens?</li></ul>
<p>Coming as a couple? Try our <a href="{G}/talk-it-over/">ten questions to talk over together</a> first.</p>"""),

dict(path="/faq/", h1="Common questions", title="Wine & Wills Seminar FAQ | Temecula Estate Planning",
     desc="Is it free? Can I bring my spouse? What if the seminar is full? Answers about our estate planning seminars in the Temecula Valley.",
     lead="Everything people ask us before they save a seat.",
     more=[(F + "/faqs", "Estate planning FAQs"), (F + "/contact", "Contact our office"), (F + "/estate-planning/three-leves-of-planning", "Our three levels of planning")],
     body=f"""<details open><summary>Does it cost anything?</summary><p>No. The seminars are free. The ones at Altisima Winery include a complimentary wine tasting, and all of them include light refreshments.</p></details>
<details><summary>Do I have to hire you?</summary><p>No. There’s no obligation, and coming to a seminar doesn’t make you a client.</p></details>
<details><summary>Can I bring my spouse, partner or a friend?</summary><p>Yes, please do. Couples often get more out of it together. One sign-up covers up to four people, including you. In a larger group, please have each person sign up.</p></details>
<details><summary>Do I need to bring documents?</summary><p>No. Just bring yourself and your questions. If you’d like to think ahead, see our <a href="/questions-to-bring/">list of questions</a>.</p></details>
<details><summary>I already have a trust. Is it still worth coming?</summary><p>Many plans need a second look after a move, a refinance, a marriage or a loss. We talk about what to check and how to tell whether your home is really in your trust.</p></details>
<details><summary>What if the seminar is full?</summary><p>You can join the waitlist. We’ll contact you if a seat opens. First-time guests have priority.</p></details>
<details><summary>What if I can’t come after all?</summary><p>Please use the link in your confirmation or call us, so someone on the waitlist can have your seat.</p></details>
<details><summary>Can I get advice about my own situation?</summary><p>The seminar gives general information to a group. For advice about your own family, you can plan a private meeting with Deanna afterward.</p></details>
<details><summary>I can’t make any of the dates. What can I do?</summary><p>You can <a href="{F}/contact">contact our office</a>, or start with the free guides on <a href="{G}/">our sister site</a>.</p></details>
<details><summary>I need an accommodation. Whom do I ask?</summary><p>Call us at <a href="tel:+19513305369">(951) 330-5369</a> before the seminar, and we’ll help.</p></details>"""),

dict(path="/404.html", hide=True, wide=True, h1="Page not found", title="Page not found | Wine & Wills", desc="This page isn’t here.",
     body='<div class="in band"><h1>This page isn’t here</h1><p class="lead">It may have moved. You can <a href="/">go to the first page</a> or <a href="/#events">see the next seminars</a>.</p></div>'),
]

from build import cards   # noqa: E402
R = B + "the-real-cost-to-your-family-of-failed-estate-planning-"
PAGES[0]["body"] = PAGES[0]["body"].replace("{CARDS1}", cards([
    ("Plain English", "Deanna explains wills, trusts, probate and powers of attorney without the legal jargon."),
    ("Your own questions", "Ask what you’ve always wondered. You can also send a question when you sign up."),
    ("Something to take home", "You’ll leave with a workbook and a checklist, so you know what to do next.")])).replace("{CARDS2}", cards([
    (R + "having-no-estate-plan-at-all", "What happens if you die without a plan?", "Probate court, who inherits, and who raises minor children."),
    (R + "relying-on-a-will-alone", "Is a will enough in California?", "What a will leaves uncovered, and how it fits into a fuller plan."),
    (B + "a-power-of-attorney-may-not-be-what-you-think", "Power of attorney: what it does", "What your agent can do, and when that authority ends."),
    (B + "how-you-hold-title-in-california-and-why-it-can-make-or-break-your-estate-plan", "How to hold title to a home", "Joint tenancy, community property and living trusts compared."),
    (B + "common-estate-planning-questions-part-1-of-2-on-how-to-handle-your-assets", "Joint ownership, TOD or trust?", "How each one passes assets on, and where it can go wrong."),
    (B + "estate-tax-exemption-2026-california", "The $15 million estate tax exemption", "What the 2026 change means for a California trust.")]))
