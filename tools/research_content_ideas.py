#!/usr/bin/env python3
"""
research_content_ideas.py — Find trending pain points and content ideas for your niche.

Uses Firecrawl to search Reddit, Twitter, and creator communities for what
your target audience is struggling with. Falls back to curated prompts if
no FIRECRAWL_API_KEY is set.

Usage:
    python tools/research_content_ideas.py [--niche "creator coaches"] [--count 20]

Output:
    Saves ideas to .tmp/content_ideas.json
    Prints summary to stdout: {"status": "ok", "ideas_found": N, "saved_to": "..."}
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY", "")
TARGET_NICHE = os.getenv("TARGET_NICHE", "creators and solopreneurs")
OFFER_DESCRIPTION = os.getenv("OFFER_DESCRIPTION", "")

# Fallback pain points when Firecrawl isn't available
FALLBACK_PAIN_POINTS = [
    {"topic": "How to get your first 1,000 followers without going viral", "source": "fallback", "pain": "audience growth"},
    {"topic": "Why your content gets views but no sales", "source": "fallback", "pain": "monetization"},
    {"topic": "The real reason most creators burn out after 6 months", "source": "fallback", "pain": "burnout"},
    {"topic": "How to price your offer without underselling yourself", "source": "fallback", "pain": "pricing"},
    {"topic": "What nobody tells you about building a personal brand in 2025", "source": "fallback", "pain": "branding"},
    {"topic": "How to turn followers into paying clients without a big audience", "source": "fallback", "pain": "sales"},
    {"topic": "The content type that gets DMs from buyers (not just fans)", "source": "fallback", "pain": "lead gen"},
    {"topic": "Why you keep attracting broke clients and how to stop it", "source": "fallback", "pain": "client quality"},
    {"topic": "How to create content consistently when you have no motivation", "source": "fallback", "pain": "consistency"},
    {"topic": "The simple DM script that books calls without being pushy", "source": "fallback", "pain": "outreach"},
    {"topic": "How one piece of content can work for 3 platforms without reposting the same thing", "source": "fallback", "pain": "content repurposing"},
    {"topic": "Why your email list isn't converting (and what to fix first)", "source": "fallback", "pain": "email marketing"},
    {"topic": "The fastest way to build authority in a saturated niche", "source": "fallback", "pain": "authority"},
    {"topic": "How to get testimonials that actually make people buy", "source": "fallback", "pain": "social proof"},
    {"topic": "What separates creators making $10k/month from those making $1k", "source": "fallback", "pain": "scaling"},
    {"topic": "How to stop creating content for free and start creating content that pays", "source": "fallback", "pain": "monetization"},
    {"topic": "The 3 mistakes killing your Instagram reach right now", "source": "fallback", "pain": "reach"},
    {"topic": "How to build an offer suite that makes clients buy again and again", "source": "fallback", "pain": "retention"},
    {"topic": "Why most coaches stay stuck at $3k/month (and the mindset shift that fixes it)", "source": "fallback", "pain": "growth mindset"},
    {"topic": "The content pillars framework that makes you never run out of ideas", "source": "fallback", "pain": "content strategy"},
]


def _search_firecrawl(query: str) -> list[dict]:
    """Run a Firecrawl search and extract pain points from results."""
    try:
        resp = requests.post(
            "https://api.firecrawl.dev/v1/search",
            headers={
                "Authorization": f"Bearer {FIRECRAWL_API_KEY}",
                "Content-Type": "application/json",
            },
            json={"query": query, "limit": 5},
            timeout=20,
        )
        if resp.status_code != 200:
            return []

        ideas = []
        for result in resp.json().get("data", []):
            title = result.get("title", "")
            description = result.get("description", "")
            url = result.get("url", "")
            if title:
                ideas.append({
                    "topic": title,
                    "description": description[:200],
                    "source": url,
                    "pain": "discovered",
                })
        return ideas
    except Exception:
        return []


def research(niche: str, count: int) -> dict:
    ideas = []

    if FIRECRAWL_API_KEY:
        # Search multiple angles
        searches = [
            f"site:reddit.com {niche} struggling with",
            f"{niche} biggest challenges 2025",
            f"how to {niche} grow online",
            f"{niche} content creator problems questions",
        ]
        for query in searches:
            results = _search_firecrawl(query)
            ideas.extend(results)
            if len(ideas) >= count:
                break
    else:
        ideas = FALLBACK_PAIN_POINTS[:count]

    # Deduplicate by topic similarity (simple substring check)
    seen = set()
    deduped = []
    for idea in ideas:
        key = idea["topic"].lower()[:40]
        if key not in seen:
            seen.add(key)
            deduped.append(idea)

    deduped = deduped[:count]

    output = {
        "generated_at": datetime.now().isoformat(),
        "niche": niche,
        "source": "firecrawl" if FIRECRAWL_API_KEY else "fallback",
        "ideas": deduped,
    }

    # Save to .tmp/
    Path(".tmp").mkdir(exist_ok=True)
    out_path = ".tmp/content_ideas.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    return {"status": "ok", "ideas_found": len(deduped), "saved_to": out_path}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--niche", default=TARGET_NICHE or "creators and solopreneurs")
    parser.add_argument("--count", type=int, default=20)
    args = parser.parse_args()

    try:
        result = research(args.niche, args.count)
        print(json.dumps(result))
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
