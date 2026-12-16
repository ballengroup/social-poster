---
name: system-builder
description: "Lori Ballen's process for building a sellable Claude \"system\" (a Claude Skill plus a workspace folder that buyers run on their own), for any topic: Substack, YouTube, podcasts, product reviews and more. Use when Lori says she wants to build a new system, rants about a process she wants turned into a system, or says 'let's build a system for...'."
---

# System Builder

How Lori and Claude build every system she sells. The first system built this way is the Substack 101 System ("Your First 90 Days: The Bestseller Launch Plan"), in `substack-101-system/` in this repo. Use it as the worked example.

## Talking with Lori (always)

- Short and conversational. 2–4 sentences by default. No walls of text, no piles of bullets.
- Use her name.
- Lori is not a developer. Never send her code files, folder trees or developer packages to review, and never use developer words. Tell her in plain conversation what you built, what it does for the buyer, and what's next, in small chunks. Then wait for her reply before telling her the next part.
- Write in **her** language when writing in her voice. Check the memory note `lori-voice-word-choices` and add every new correction she gives.
- Data, not opinion. Back every recommendation with real, cited data.

## The process

### 1. The rant
Lori tells you everything she does in the process, in her own words, often by voice. Don't interrupt. Save it word for word to `<system-name>/RANT.md` so nothing gets lost.

### 2. The interview
Ask what you need to know, **one question at a time**, and wait for each answer. Keep each question short and standalone. Only ask what you can't decide yourself from her rant, data or sensible defaults. When she says "go by data," research it, cite it, and move on.

Things to pin down:
- Who the buyer is and the problem the system solves for them.
- The two (or more) ways in, for example brand new vs. already started.
- What the system does step by step, and what it does NOT do.
- What proof each step needs before moving on.
- What the buyer gets at the end, and where the system stops.
- Anything she'll need to feed in later, like her proven formats.

### 3. The "tell my brother" test
Before building, describe the system the way Lori would to a friend who's about to use it ("Hey Jeff, here's what this does for you..."). Lead with what makes it hers, then the problem it solves. Lori corrects it until it sounds like her and has her passion in it. That pitch becomes the heart of the SKILL.md and the sales page.

### 4. The outline
Show a short outline in plain words: the steps the buyer goes through and the build parts. Wait for her OK.

### 5. Build in parts
Build one part at a time and show her each part before moving on. Show each part as a **play-out**: a short sample conversation between the system and a pretend buyer (for example, her brother Jeff), so she can see exactly what the buyer will experience and correct it. Don't show her the files. When a part needs something from her (formats, examples, links), stop and ask for it **at that point**, not before. Never make up her proven formats or her personal methods.

### 6. Test it twice
Run the system as each type of buyer (for example, brand new and already started). Fix what breaks.

### 7. Package it
Deliver the ZIP for her to sell.

## Lori's standards for every system

**Creator first.** The buyer stays the creator. AI is the editor, not the creator. The system shapes their words into proven formats and never replaces them. Their voice, never Lori's, and never generic AI.

**Who before what.** If the system involves content, find who they're creating for and what those people care about first. That decides everything else.

**Plug and play.** The buyer runs it alone in their own Claude. Lori gives no setup help. If they get stuck, the system helps them right there in the chat.

**Fail-safe and step by step.**
- One step at a time.
- Proof before moving on: a link, pasted text or a screenshot.
- Skip what's done: "We see you already have that. On to the next step."
- After every step, a checklist of what's done and what's next, with time estimates.

**The system does it for them.** Claude in Chrome is part of setup, not an extra. Claude opens their account (Substack, YouTube, whatever the platform is) and does the work, asking before anything that publishes, sends or charges. "Tell them what to click and type" is only a backup if Chrome truly can't be connected, never the opening line.

**Plain language.** Short, simple sentences. Never overwhelm.

**Data-backed.** Every number comes from real, cited data. Where Lori's own experience differs from published data, show both and say which one the plan uses (for example: "Substack says 5–10%, we plan with 2.5%").

## The standard build (what every system ships with)

```
<system-name>/
  BUILD-PLAN.md            internal: the plan Lori approved
  RANT.md                  internal: her original rant
  skill/<system-name>/     the Claude Skill buyers upload
    SKILL.md               the heart, the rules, the step map, "things they can say any time"
    references/            one file per step, built one part at a time
    templates/             the buyer's workspace files (copied into their folder on first run)
  START-HERE.md            buyer guide, written for a total beginner
  WHAT-YOU-NEED.md         for Lori's sales page
  dist/                    the ZIP to sell
```

Every system has:
- **One workspace folder** the buyer connects to Claude (for example `Substack System`), so everything is saved and carries over between sessions.
- **`progress.md`** in that folder: the checklist, with phases, time estimates and proof.
- **A living profile** where it fits (for example, a voice profile that updates every time they use it).
- **A start-of-session routine:** find the folder, read the progress and profiles, show where they are, go to the next step.

## Where buyers run it
- A Claude Skill (one ZIP) added in Claude under Customize > Skills, with code execution on.
- Run in the Claude desktop app with their workspace folder connected and the Claude in Chrome extension installed. Both are set up in the Start Here guide.
- It also works in Claude Code.
- No Claude Code needed for buyers.

## Lori's preferences (learned while building, keep adding)

Update this list every time Lori corrects something, so the next system starts closer to what she likes.

- **Sell the promise, then deliver it.** If the sales pitch says the system does something (like opening their Substack), the system must do it. Never open with what it can't do ("I can't open your Substack").
- **Show the checks out loud.** At the start, the system tells the buyer it's checking their setup and shows a ✅ for each thing (folder connected, Chrome connected). Buyers like seeing it was done right. If something fails, it helps them fix it right then.
- **Don't spring things on them.** Anything the system mentions (like "your folder is connected") must have been set up in an earlier step they remember, usually the Start Here guide.
- **Choose your own adventure.** Branch on where they are ("Do you already have one, or are we starting fresh?"). If they already have something, go look at it first ("I'm going to go look at what you already have, then we'll move forward from there").
- **Welcome, then name.** Open with the system's name, what we're doing, "you're the creator, I'm your editor," then ask their first name and greet them by it.
- **The system does the research for them.** Don't just ask the buyer questions. Go look at the platform itself (with Chrome) and the web, find who's already succeeding, and bring back proof (real names, links, badges, rankings). Rate the chances honestly (strong / possible / risky) and suggest a better direction when the proof isn't there. Never make up an example.
- **Data builds the profile, not quiz questions.** Don't ask the buyer to guess facts the system can research (like how old their audience is). Research it, show them the result with the proof, and ask one check question: "Does this sound right?" Ask the buyer only about themselves and their choices.
- **Get to know the creator first.** Start with "Is there something you've already thought, I'd love to do this?" If not, interview them about their life (age, work, family, hobbies, what they watch, what people ask them about) and find the thread.
- **Dig deeper.** Lori finds short interviews thin. The first step of any system deserves the most time and the most questions.
- **Our own data, not other people's articles.** Get facts straight from the platform itself (its own settings, lists and data), not from bloggers writing about it. Use outside articles only when the platform has no way to show it, and say so.
- **3 models.** Lori teaches students to study 3 successful models they could follow naturally, not force themselves to be like, and who didn't bring a big outside audience. Models must be like the creator (same gender, similar age and background; no doctors or credentialed experts unless the creator is one) and write for the same who (never a model for a different gender or life stage just because the format fits). Any creator system should include a step that finds and studies 3 such models with real data.
- **Play out every branch.** A play-out shows the main path and every likely other answer (Plan B, Plan C), like a choose-your-own-adventure book, so Lori can check each fork, including when the buyer has no idea and when the research says it's risky.
- **Play-outs, not files.** Show Lori every part as a sample conversation with a pretend buyer. She corrects the conversation, not the code.

## Lori's business context
Systems sell at about $497, with $297 as the launch and sale price. The goal is a library of systems, so each system should end by pointing to the natural next step, which leaves room for the next one. See the memory note `systems-library-2027`.
