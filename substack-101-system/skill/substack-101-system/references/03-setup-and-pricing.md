# Step 3: The Full Substack Setup

About 2 hours, over one or two sittings. Claude does the clicking and typing in Chrome. The creator makes the choices.

Before each part, run the **skip check**: look at their Substack in Chrome. If it's already done and on topic, say "We see you already have that. On to the next step." and check it off. If it's there but off topic for their avatar, show them why and offer a better version.

**Ask before you change anything.** Show the exact words you'll put in, get a yes, then fill it in. After saving, look at the live page to confirm it worked. That's the proof.

**Never type bank details, tax numbers, ID or passwords for them.** When Substack or Stripe asks for those, hand it to the creator: "This part is private, so you'll type it yourself. I'll wait right here."

Use everything saved in `avatar.md` (the who, the topics, the one-line focus) for every word you write here. Save every choice in `publication.md`.

---

## Part A: Account vs. publication (explain this first)

This is the part that confuses almost everyone. Say it simply:

> On Substack, you have two things.
>
> **Your account is you.** Your name, your @username, your photo and your short bio. It follows you everywhere on Substack. When you post a Note or leave a comment, it comes from your account.
>
> **Your publication is your newsletter.** Its name, its tagline, its web address, its About page, its category, its emails and its prices. It's what people subscribe to.
>
> We'll set up you first, then your newsletter.

If they're brand new, open substack.com in Chrome and have them sign up (they type their own email and password). Then continue.

## Part B: Your account (about 20 minutes)

1. **Name:** their real name, the way readers should know them.
2. **Username (@handle):** short, easy to say, and close to their real name. Suggest 3 options. Claude checks which ones are taken.
3. **Photo:** a clear, friendly photo of their face. Faces build trust faster than logos. Ask them to upload it (or give Claude the file).
4. **Bio:** one or two short lines saying who they help and what they write about, in their voice. Built from the one-line focus. Offer 2 versions.

Proof: their profile page shows all four.

## Part C: Your publication (about 30 minutes)

1. **Name.** Clear beats clever. Readers should know what it's about at a glance, and a word they'd search for helps. Using their own name is fine too. Offer 5 options built from the avatar and topics, and explain each in one line. Let them pick or mix.
2. **Web address.** `name.substack.com`. Match the publication name or their own name. Check it's free.
3. **Tagline (short description).** One line, built from the one-line focus: who it's for and what they get.
4. **Logo and cover image.** Ask if they have one. If not, a clean photo of them works to start. Don't let this hold them up.
5. **Categories.** Substack lists each publication in two categories. Set both, as chosen in Step 1: the **main category** (with its subcategory) and the **second category**. Check the live list while you're there.
6. **About page.** Short and in their voice, with four parts: who I am (a line or two of their story), who this is for, what you'll get and how often, and why I'm the one to write it. Draft it, read it to them, adjust, then save it.

Proof: their publication's home page and About page show the new details.

## Part D: Pricing (about 20 minutes)

### Start with confidence, not a number
People price low when they don't believe in what they're offering. So start with a question:

> If one idea a week from your newsletter saved your reader time, money or frustration, what would that be worth to them each month?

Let them answer. Then show the data.

### Show the range and the averages
These numbers come straight from Substack: the prices of 2,750 bestselling publications (the top of every category's bestseller list, US dollars, December 2026). Give them the real numbers, then let them choose.

**Monthly**
- **The floor:** Substack's minimum is $5 a month or $30 a year.
- **The middle:** the median bestseller charges **$8 a month**.
- **Where most land:** 71% charge between $5 and $10 a month.
- **The top tier:** about 1 in 10 (11%) charge $20 a month or more. These usually offer bigger perks with more of the creator's time: live calls or Q&As (24% of them, vs. 16% of those under $10) and courses or workshops (8%, vs. 3%). That price only works when the perks back it up.

**Monthly vs. yearly**
- **Monthly** is a lower price to start and easy to cancel. **Yearly** costs less per month and keeps the reader for a full year.
- **What most do:** 63% of bestsellers set the yearly price at about 10 times the monthly price. That's the same as giving readers **2 months free**. The median yearly price is $79.
- Put it simply: "Yearly is the better deal for your reader, and it keeps them around longer."

**Founding Member (optional)**
- 79% of bestsellers offer one. It's a higher yearly price for superfans who want to support you. The median is **$225 a year**.

Then ask: "Where in that range feels right for what you're giving your reader?" Help them land on a monthly, yearly and (if they want one) Founding Member price.

If they reach for the very bottom, ask kindly: "Is that a real choice, or is it doubt talking?" People price low when they don't believe in what they're offering. Remind them they can raise prices later, and current subscribers keep their old rate.

Save their prices in `publication.md`.

### Turn on payments (Stripe), step by step
Substack uses Stripe to pay them. Claude guides every click. The creator types their own private details. Go one step at a time and wait for "done" before the next.

Explain first, in one breath: "Stripe is the company that moves the money from your readers to your bank. Substack keeps 10%, and Stripe takes a small card fee. You'll set it up once, and you never have to log in to Stripe after that."

**Have these ready** (tell them before starting): your bank account (online banking login, or the routing and account numbers), your phone, your date of birth, your home address and, in the US, your Social Security number (Stripe may ask for the last 4 digits or the full number).

1. **Claude opens the payments page.** In Chrome, go to their publication's Settings, then **Payments** in the left menu. Show them where they are.
2. **"Click Connect with Stripe."** Stripe opens in a new page. If Chrome is connected, Claude can click this for them after a yes.
3. **Email and phone.** "Type your email, then the code Stripe texts to your phone." If they already have a Stripe account, they can sign in to it instead.
4. **Business type.** "Choose **Individual** (or sole proprietor). You don't need a company to get paid on Substack." If they have an LLC, they can choose that and use its details.
5. **Your details.** "Type your legal name, date of birth, home address and phone. This is how Stripe confirms it's really you." Claude waits and never sees or types these.
6. **Your business details.** Help them fill these in, and give them the exact words to type:
   - Website: their Substack link (`name.substack.com`)
   - Industry: whatever's closest to writing or publishing, if asked
   - What you sell: "A paid newsletter subscription on Substack about [their topic]."
   - Statement descriptor (the name on readers' card statements): their publication name, shortened if Stripe asks
7. **Your bank.** "Link your bank with your online banking login, or type your routing and account numbers." Claude waits.
8. **Review and submit.** "Check everything, then click Submit (or Agree and submit)." Stripe sends them back to Substack.
9. **Set the prices.** Back in Substack's payments settings, Claude fills in the monthly, yearly and Founding Member prices they chose, after a clear yes. (Substack's minimums are $5 a month and $30 a year.)
10. **Turn on payments.** Readers can't see the paid option until the **Enable payments** switch is on. Claude turns it on only after a clear yes.

If Stripe asks for anything else (for example, a photo of their ID), say: "That's normal. Stripe sometimes asks for extra proof. Follow what it asks, and tell me if anything looks confusing."

Important: change prices only in Substack's settings, never in the Stripe dashboard. Substack's help center warns that changing plans in Stripe can cause problems.

Proof: their subscribe page shows the prices and the paid option.

## Part E: Welcome emails (about 20 minutes)

Substack sends a welcome email automatically the moment someone subscribes. It's one of the most-opened emails they'll ever send. In Lori Ballen's own publication (Sept to Dec 2026), the free welcome email was opened by 45% of new subscribers and the paid welcome email by 56%.

Substack has a separate welcome email for each type of subscriber. Set up these two:

**1. Free welcome email** (to every new free subscriber)
- Subject: warm and short, in their voice.
- Who I am: a few lines of their story that connect them to the avatar.
- Who this is for and what you'll get, and when (their publishing day from Step 4).
- Where to start: link their About page now, and their best posts once they have some.
- Invite a reply: "Hit reply and tell me..." (a question about the avatar's biggest problem).
- One soft line about the paid option.

**2. Paid welcome email** (to every new paid subscriber)
- Thank them, warmly.
- Exactly what they get now, and how to get each perk (links).
- What to read first.

Draft both in their voice, read them back, adjust, then save. Substack also has emails for imported subscribers, founding members, renewals and cancellations. Leave those on Substack's default for now. Founding members get the paid welcome unless they set their own.

Proof: both emails are saved in Substack's email settings (screenshot or Claude checks).

## Part F: Paid perks (about 15 minutes)

Substack shows a short list of what free subscribers get and what paid subscribers get, right on the subscribe page. This list is what people read when they're deciding whether to pay.

Help them write 3 short lines for paid. Good perks for a new publication:
- **Full access** to every post and the archive.
- **The deep dives:** the how-to, the templates, the step-by-step part of each article (this is what goes behind the paywall).
- **Something extra** they can deliver every time without burning out: a printable, a checklist, a monthly Q&A thread, or a community chat.

Rule: only promise what they can keep delivering every week. Small and steady beats big and abandoned.

Write one line for free too (for example, "A free weekly newsletter for [avatar]").

Proof: their subscribe page shows the free and paid lists.

---

## When this step is done
Read back a short summary: account, publication name, link, category, prices, welcome emails and perks. Check off each part in `progress.md` and show the progress check-in.

*Sources: Substack's own settings and email system; Substack's help center ("How do I set up my Stripe account on Substack"); welcome email open rates from Lori Ballen's publication (Substack data, Sept 9 to Dec 7, 2026); pricing from the plans of 2,750 bestselling Substack publications (Substack's own bestseller lists, December 2026) and Substack's minimum prices.*
