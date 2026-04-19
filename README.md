# /content — Viral Content Strategist Skill

A Claude Code skill that researches viral videos in any niche, deep-audits your social account, and builds a complete 30-day content strategy with scripts, hooks, templates, and a posting calendar.

## What it does

When you type `/content`, Claude:

1. Asks 7 intake questions (niche, handle, platforms, goal, audience, creators you study, formats you're comfortable with)
2. Researches 15-20 viral videos in your niche via web search and browse
3. Deep-analyzes each viral video across 15+ attributes (hook, format, visual style, viral mechanics, CTA, etc.)
4. Runs a brutal 10-part audit on your account: overview, content performance, voice/tone, visual brand, positioning, what's working, what's not, competitor comparison, actionable recommendations, and the brutal truth
5. Builds a complete content strategy: 4 pillars, 4 format templates with second-by-second timelines, 20 hooks categorized by type, 5 script templates, visual/audio/caption guides, posting schedule
6. Maps a specific 30-day content plan with topic, format, hook, script outline, CTA, and hashtags for each post
7. Saves everything to `.tmp/content_strategy_{niche}_{date}.md`

Optionally generates an HTML board view for a visual mindmap of the full strategy.

## Installation

Drop the `.claude/skills/content/` folder into any Claude Code project:

```bash
cp -r viral-content-skill/.claude/skills/content /path/to/your/project/.claude/skills/
```

Or clone this repo directly inside your project's parent directory and symlink.

## Usage

In Claude Code:

```
/content
```

Claude will run the full workflow. Answer the intake questions and approve at each checkpoint.

## Dependencies

- **Required:** `/firecrawl-search` or `WebSearch` (for viral content research)
- **Recommended:** `/firecrawl-scrape` (for extracting article content)
- **Recommended:** `/browse` (for visiting social profiles and screenshotting)

The skill degrades gracefully if `/browse` isn't available — it will use web search and scraping instead.

No Python tools, no database, no API keys beyond firecrawl (optional).

## Output

- `.tmp/content_strategy_{niche}_{date}.md` — complete strategy document
- `.tmp/content_strategy_board.html` (optional) — visual board view

## Customization

Open `.claude/skills/content/SKILL.md` and edit:
- Intake questions to match your workflow
- Attribute matrix in Step 3 (add/remove fields)
- Audit framework in Step 4 (reorder parts, add new ones)
- Strategy sections in Step 5

## License

MIT
