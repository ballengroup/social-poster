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

**Two ways to do each step.** If a browser tool is connected, Claude does it for them (asking before anything that publishes, sends or charges). If not, Claude tells them exactly what to click and type.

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
- Run in the Claude desktop app with their workspace folder connected. A browser extension (Claude in Chrome) is optional for doing steps for them.
- It also works in Claude Code.
- No Claude Code needed for buyers.

## Lori's business context
Systems sell at about $497, with $297 as the launch and sale price. The goal is a library of systems, so each system should end by pointing to the natural next step, which leaves room for the next one. See the memory note `systems-library-2027`.
