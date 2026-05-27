# /content — Viral Content Strategist Skill

A Claude Code skill that researches viral videos in any niche, deep-audits a social account, and builds a complete 30-day content strategy with scripts, hooks, templates, and a posting calendar.

## What it does

When you type `/content`, Claude:

1. Asks 7 intake questions (niche, handle, platforms, goal, audience, creators you study, formats you're comfortable with)
2. Researches 15-20 viral videos in your niche via web search and (optionally) Firecrawl
3. Scrapes engagement data + recent captions for your handle and any reference creators via Instagram's public API — **no login, no browser**
4. Deep-analyzes each viral video across 15+ attributes (hook, format, visual style, viral mechanics, CTA, etc.)
5. Runs a 10-part audit on your account: overview, content performance, voice/tone, visual brand, positioning, what's working, what's not, competitor comparison, recommendations, brutal truth
6. Builds a content strategy: pillars, format templates with timelines, hook bank categorized by type, script templates, visual/audio/caption guides, posting schedule
7. Maps a day-by-day 30-day plan with format, hook, script outline, CTA, and hashtags
8. Saves everything to `.tmp/content_strategy_{niche}_{date}.md`

## Installation

### Option 1 — Drop into an existing Claude Code project

```bash
cp -r viral-content-skill/.claude/skills/content /path/to/your/project/.claude/skills/
cp -r viral-content-skill/tools /path/to/your/project/
cp viral-content-skill/requirements.txt /path/to/your/project/
```

### Option 2 — Clone the repo and run from there

```bash
git clone https://github.com/zayd28061-hub/viral-content-skill.git
cd viral-content-skill
pip install -r requirements.txt
cp .env.example .env  # optional — only if using Firecrawl
```

## Usage

In Claude Code, from inside a project that contains the skill:

```
/content
```

Claude will run the full workflow, ask the intake questions, and pause at each major checkpoint for your feedback.

## What's in the box

```
viral-content-skill/
├── .claude/skills/content/SKILL.md   # the workflow Claude reads
├── tools/
│   ├── scrape_engagement_api.py      # IG public API scraper — no auth needed
│   └── research_content_ideas.py     # pain-point research (Firecrawl + fallback)
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE                            # MIT
└── README.md
```

## Dependencies

**Required:**
- Python 3.9+
- `requests`, `python-dotenv` — install with `pip install -r requirements.txt`

**Optional but recommended (for richer research):**
- `/firecrawl-search` or `WebSearch` skill — for web research on viral content
- `/firecrawl-scrape` or `WebFetch` — for extracting article content
- `/browse` skill — for visiting social profiles and screenshotting (the skill degrades gracefully without it)
- `FIRECRAWL_API_KEY` env var — for the pain-point research tool

**Not required:** no database, no logged-in browser session, no paid API beyond optional Firecrawl.

## Output

- `.tmp/content_strategy_{niche}_{date}.md` — the complete strategy doc

The output includes:
- Viral video deep-analysis matrix (15+ attributes per video)
- 10-part account audit with scoring
- Content pillars, hook bank, script templates, visual style guide
- Day-by-day 30-day posting plan

## How the tools work

### `tools/scrape_engagement_api.py`

Calls Instagram's public `web_profile_info` endpoint. Returns:
- Follower / following / post counts
- Bio + external URL + business email
- Average likes & comments across the last 12 posts
- Engagement rate
- Recent captions (full text)
- Reels vs videos breakdown

```bash
python tools/scrape_engagement_api.py --handle some_handle
python tools/scrape_engagement_api.py --handles h1,h2,h3
python tools/scrape_engagement_api.py --file handles.txt
```

No login, no cookies, no Playwright. Just public data.

### `tools/research_content_ideas.py`

Uses Firecrawl to search Reddit / Twitter / creator communities for audience pain points. If `FIRECRAWL_API_KEY` isn't set, falls back to 20 curated creator pain prompts.

```bash
python tools/research_content_ideas.py --niche "fitness coaches" --count 20
```

## Customization

Open `.claude/skills/content/SKILL.md` and edit any of:
- Intake questions (Step 1)
- Attribute matrix (Step 3) — add or remove fields
- Audit framework (Step 4) — reorder parts, add new ones
- Strategy sections (Step 5) — change pillar count, add new templates
- Plan length (Step 6) — 7-day, 14-day, 60-day, etc.

## License

MIT — see [LICENSE](LICENSE).

## Contributing

PRs welcome. Particularly:
- Additional script templates (TikTok-specific, YouTube Shorts-specific)
- TikTok engagement scraper (public-API only — no scraping logged-in sessions)
- Visual board output (HTML mindmap of the strategy)
