---
name: content
description: "Viral content strategist. Discovers viral videos in any niche, deep-analyzes why they performed, runs a brutal 10-part audit on the user's account, and builds a complete 30-day content strategy with scripts. Use when: '/content', 'content strategy', 'viral video research', 'what should I post', 'audit my account', 'content plan'."
user-invocable: true
---

# Viral Content Strategist

Research what's going viral in any niche, deep-analyze the user's account, and build a proven content strategy with scripts, templates, and a 30-day plan.

Standalone skill — uses only firecrawl and browse. No Python tools or API keys required beyond firecrawl.

## Step 1: Intake — Ask Questions First

Before doing anything, ask:

1. **What's your niche?** (fitness, SaaS, skincare, personal finance, etc.)
2. **What's your Instagram/TikTok handle?** (referred to as `{user}` throughout)
3. **What platforms do you post on?** (Instagram Reels, TikTok, YouTube Shorts, or all)
4. **What's your goal?** (grow followers, drive sales, build authority, get clients)
5. **Who's your target audience?** (age, interests, pain points)
6. **Any creators you admire or want to study?** (optional — provide handles or URLs)
7. **What formats are you comfortable with?** (talking head, voiceover, text overlay, montage)

Wait for answers before proceeding.

## Step 2: Viral Video Discovery

Find 15-20 viral videos in `{user}`'s niche using three layers:

**Layer 1 — Web search for viral content roundups:**

Use `/firecrawl-search` (or `/web-search` / `WebSearch` if firecrawl unavailable) with queries like:
- `"viral {niche} TikTok [current year]"`
- `"top {niche} Instagram Reels trending this month"`
- `"{niche} content creator going viral"`
- `"trending {niche} short form video hooks"`
- `"{niche} TikTok hooks that went viral"`
- `"best performing {niche} reels"`

For each promising result, use `/firecrawl-scrape` to extract the full article content. Collect video examples with whatever metrics are available.

**Layer 2 — Trending pain points and topics:**

Use `/firecrawl-search` to search Reddit, Twitter, and creator communities for what the target audience is struggling with. Queries like:
- `"{niche} reddit complaints"`
- `"{niche} problems" site:reddit.com`
- `"{niche} twitter thread viral"`

**Layer 3 — Creator-specific research:**

If the user provided specific creator handles, use `/browse` to:
- Visit their Instagram/TikTok profiles
- Screenshot their top-performing posts
- Note follower counts, engagement indicators, posting patterns

If `/browse` is unavailable, use `/firecrawl-scrape` on the creator's profile URL to extract what's public.

**Checkpoint:** Present all findings to the user. Get approval before proceeding to deep analysis.

## Step 3: Deep Video Analysis

For the top 10-15 viral videos found, analyze each one across the full attribute matrix:

| Attribute | What to extract |
|-----------|----------------|
| **Metrics** | View count, like count, comment count, share count |
| **Hook** | First 3 seconds — what appears on screen or what's said |
| **Format** | Talking head / text overlay / montage / training footage / etc |
| **Topic** | Subject matter and specific angle taken |
| **Length** | Video duration |
| **Setting** | Indoor / outdoor / studio / car / etc |
| **Visual style** | Appearance, camera angles, lighting |
| **Text overlay style** | Font, placement, animation, color |
| **Audio type** | Original audio, trending sound, voiceover, music |
| **CTA** | What the viewer is asked to do |
| **Account type** | Personal brand / faceless / business / creator |
| **Follower count** | How big the account is |
| **Caption strategy** | Length, tone, hashtags, emoji use |
| **Posting time** | When it was posted (if visible) |
| **Viral mechanics** | WHY it performed — pattern interrupt, curiosity gap, controversy, relatability, authority, transformation, before/after, social proof |

For any videos where article data is incomplete, use `/browse` to visit the actual video URL and extract visible information.

**Output:** A structured analysis table. Present to user before proceeding.

## Step 4: Deep Account Audit (10-Part Framework)

This is the core of the skill. Everything uses `{user}`'s handle.

**Data collection:**

Use `/browse` to:
- Visit `{user}`'s profile
- Screenshot the grid (overall aesthetic)
- Scroll through recent posts/reels
- View individual post pages for metrics and captions
- Capture bio, follower count, highlights

If `/browse` is unavailable, use `/firecrawl-scrape` on the profile URL to extract public data.

---

### Part 1 — Account Overview

Extract:
- Current follower count
- Number of posts
- Bio text (exact wording)
- Profile photo description
- Link in bio (if any)
- Highlights — how many, what are they titled, what's in each one

---

### Part 2 — Content Performance Analysis

Look at `{user}`'s last 30 posts/reels. For each note:
- View count (if visible)
- Topic/subject
- Format (talking head / text overlay / montage / etc)
- Hook (first 3 seconds — what appears or what's said)
- Caption style (length, tone, lowercase/uppercase, emoji use)
- Engagement rate estimate (likes + comments relative to views/followers)

Then determine:
- **Top 5 posts** (highest engagement) — what do they have in common?
- **Bottom 5 posts** — what pattern explains underperformance?
- What topics get the most engagement vs what topics get ignored?
- What format does `{user}` use most often?
- Is there a format `{user}` is NOT using that they should be?

---

### Part 3 — Voice & Tone Analysis

Read through 15-20 of `{user}`'s captions. Extract:
- Sentence structure (short/long, fragments/complete)
- Tone (motivational / blunt / educational / casual / commanding)
- Language patterns (repeated phrases, signature lines)
- Emoji use (frequency, which ones, placement)
- Capitalization style
- Punctuation patterns
- How they end captions (CTA style)
- Do they use questions? Exclamation points? Lists?

Then answer:
- In 3 sentences, describe `{user}`'s writing voice
- What makes their captions sound like THEM vs generic content
- One thing they do consistently well in captions
- One thing that's inconsistent or could improve

---

### Part 4 — Visual Brand Analysis

Look at `{user}`'s grid (the overall aesthetic). Determine:
- Is there visual consistency? (color palette, lighting, angles)
- Most common setting
- Do they show their face or stay faceless?
- Does the grid look intentional or random?
- If you scrolled past this page, what would make you stop vs keep scrolling?

---

### Part 5 — Positioning & Differentiation

Answer:
- Based on content, who is `{user}`'s target audience?
- What makes them different from every other account in their niche?
- What's their unique selling point that shows up in content?
- If they disappeared tomorrow, what would their audience miss that they can't get elsewhere?
- What does `{user}` do that 1000 other accounts also do?

---

### Part 6 — What's Working

List 5 things `{user}` is doing RIGHT.
Be specific. Not "good content" — explain exactly what's good and why it works.

---

### Part 7 — What's Not Working

List 5 things holding `{user}` back from growth.
Be brutally honest. What's killing reach? What looks amateur? What's inconsistent? What doesn't match their stated goals?

---

### Part 8 — Competitor Comparison

Find 3 accounts in `{user}`'s niche that are performing better (more followers or higher engagement).

For each competitor:
- Account handle
- Follower count
- What they do differently than `{user}`
- One specific thing `{user}` could learn from them

Use `/firecrawl-search` or `WebSearch` to find competitors, then `/browse` or `/firecrawl-scrape` to analyze their profiles.

---

### Part 9 — Actionable Recommendations

Based on everything analyzed:
- **3 things to STOP doing immediately**
- **3 things to START doing this week**
- **3 things to DOUBLE DOWN on** (what's already working that `{user}` is underutilizing)

---

### Part 10 — The Brutal Truth

If you were a brand manager hired to grow this account to 100K followers in 6 months:
- What's the #1 thing holding `{user}` back right now?
- What's the #1 quick win they could implement today?
- On a scale of 1-10, how strong is their personal brand right now? Why that score?
- What's their biggest missed opportunity?

---

**Output format:** Organize everything clearly with headers. Be direct. Use bullet points where it makes sense. If something is bad — say it's bad and explain why. If something is good — say why it works.

## Step 5: Build Content Strategy

Synthesize viral research + account audit into a complete strategy:

1. **Content Pillars** — 3-5 recurring themes based on what's viral in the niche + `{user}`'s strengths
2. **Video Format Templates** — 3-4 proven formats with exact structure: hook type → body structure → CTA
3. **Hook Bank** — 15-20 proven hooks adapted from viral videos found, categorized by type (curiosity gap, bold claim, pattern interrupt, question, controversial take, result, identity)
4. **Script Templates** — 3-5 fill-in-the-blank scripts based on viral patterns, written in `{user}`'s voice and tone from Part 3
5. **Visual Style Guide** — camera angles, text overlay placement, lighting, backgrounds based on what's working
6. **Audio Strategy** — trending sounds vs original audio vs voiceover recommendations
7. **Caption & Hashtag Templates** — written in `{user}`'s voice, based on patterns from viral content
8. **Posting Schedule** — best times, frequency, platform-specific cadence

Show to user for feedback and iterate.

## Step 6: 30-Day Content Plan

Build a specific 30-day plan. Each day includes:
- **Topic** — mapped to a content pillar
- **Format** — which video format template to use
- **Hook** — pulled from the hook bank or custom
- **Script outline** — bullet-point structure using a script template
- **CTA** — what the viewer should do
- **Hashtags** — from the hashtag templates

The plan should front-load quick wins from Part 10 and lean into what's already working from Part 6.

## Step 7: Save Deliverable

Save the complete strategy to:
```
.tmp/content_strategy_{niche}_{date}.md
```

The document should include all sections: Viral Video Analysis, 10-Part Account Audit, Content Strategy, and 30-Day Plan. Organized with clear headers, bullet points, direct language. Nothing held back.

Report the file path to the user.

## Optional: Visual Board Output

If the user asks for a visual mindmap, board, or dashboard view, generate an HTML file at `.tmp/content_strategy_board.html` with:
- Account diagnosis cards (kanban style: State / Killing Growth / What's Working)
- Stats summary row (brand score, key numbers)
- Competitor intel cards
- Content pillar breakdown with percentages
- Video format templates with second-by-second timelines
- Hook bank tagged by category
- Action plan (Stop / Start / Double Down)
- 30-day calendar color-coded by pillar
- Bio rewrite (before/after)

Read any project `DESIGN.md` if present to match brand aesthetics. Otherwise default to a clean dark theme.

## Dependencies

This skill requires:
- `/firecrawl-search` OR `WebSearch` — for web research on viral content
- `/firecrawl-scrape` OR equivalent — for extracting article content (optional but helpful)
- `/browse` — for visiting social profiles and screenshotting (optional — skill degrades gracefully without it)

No Python tools, no API keys beyond firecrawl (if used), no database required.
