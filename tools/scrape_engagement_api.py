#!/usr/bin/env python3
"""
scrape_engagement_api.py — Fetch Instagram engagement data via public API.

No browser needed. Runs fully in background. Uses Instagram's web profile
API endpoint to get follower count, recent post likes/comments, and
calculates engagement rate.

Usage:
    python tools/scrape_engagement_api.py --handle <handle>
    python tools/scrape_engagement_api.py --handles handle1,handle2,handle3
    python tools/scrape_engagement_api.py --file /path/to/handles.txt

Output (stdout):
    {
      "status": "ok",
      "results": [...],
      "errors": []
    }
"""

import argparse
import json
import os
import sys
import time

import requests
from dotenv import load_dotenv

load_dotenv()

BATCH_DELAY = float(os.getenv("IG_API_BATCH_DELAY", "1.5"))

IG_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "X-IG-App-ID": "936619743392459",
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
}


def scrape_handle(handle: str) -> dict:
    """Fetch engagement data for a single handle via Instagram's public API."""
    handle = handle.strip().lstrip("@").lower()
    url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={handle}"

    try:
        resp = requests.get(url, headers=IG_HEADERS, timeout=15)

        if resp.status_code == 404:
            return {"handle": handle, "status": "not_found"}

        if resp.status_code == 429:
            return {"handle": handle, "status": "rate_limited"}

        if resp.status_code != 200:
            return {"handle": handle, "status": "error", "message": f"HTTP {resp.status_code}"}

        data = resp.json()
        user = data.get("data", {}).get("user")

        if not user:
            return {"handle": handle, "status": "not_found"}

        followers = user.get("edge_followed_by", {}).get("count", 0)
        following = user.get("edge_follow", {}).get("count", 0)
        post_count = user.get("edge_owner_to_timeline_media", {}).get("count", 0)
        bio = user.get("biography", "")
        full_name = user.get("full_name", "")
        is_private = user.get("is_private", False)
        category = user.get("category_name") or user.get("category_enum") or ""

        if is_private:
            return {
                "handle": handle,
                "instagram_url": f"https://www.instagram.com/{handle}/",
                "followers": followers,
                "following": following,
                "posts": post_count,
                "full_name": full_name,
                "engagement_rate": None,
                "status": "private",
            }

        # Calculate engagement from recent posts
        posts = user.get("edge_owner_to_timeline_media", {}).get("edges", [])
        likes = []
        comments = []
        captions = []

        reels_count = 0
        videos_count = 0
        for post in posts[:12]:
            node = post.get("node", {})
            likes.append(node.get("edge_liked_by", {}).get("count", 0))
            comments.append(node.get("edge_media_to_comment", {}).get("count", 0))
            caption_edges = node.get("edge_media_to_caption", {}).get("edges", [])
            if caption_edges:
                captions.append(caption_edges[0].get("node", {}).get("text", ""))
            ptype = node.get("product_type") or node.get("__typename") or ""
            if "clips" in ptype.lower():
                reels_count += 1
            elif node.get("is_video"):
                videos_count += 1

        avg_likes = sum(likes) / len(likes) if likes else 0
        avg_comments = sum(comments) / len(comments) if comments else 0

        engagement_rate = None
        if followers > 0:
            engagement_rate = round((avg_likes + avg_comments) / followers, 6)

        # Extract emails from bio + captions
        import re
        email_re = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
        emails = set(email_re.findall(bio))
        for c in captions:
            emails.update(email_re.findall(c))
        # IG API also exposes business_email / public_email occasionally
        for k in ("business_email", "public_email", "business_contact_method"):
            v = user.get(k)
            if v and isinstance(v, str) and "@" in v:
                emails.add(v)
        emails_list = sorted(emails)
        primary_email = emails_list[0] if emails_list else None

        return {
            "handle": handle,
            "instagram_url": f"https://www.instagram.com/{handle}/",
            "engagement_rate": engagement_rate,
            "followers": followers,
            "following": following,
            "posts": post_count,
            "avg_likes": round(avg_likes, 2),
            "avg_comments": round(avg_comments, 2),
            "full_name": full_name,
            "email": primary_email,
            "emails": emails_list,
            "external_url": user.get("external_url") or "",
            "business_phone": user.get("business_phone_number") or "",
            "reels_count": reels_count,
            "videos_count": videos_count,
            "niche": category if category else None,
            "bio": bio,
            "captions": captions,
            "status": "ok",
        }

    except requests.Timeout:
        return {"handle": handle, "status": "timeout"}
    except Exception as e:
        return {"handle": handle, "status": "error", "message": str(e)}


def scrape_batch(handles: list[str]) -> dict:
    """Scrape multiple handles with delay between requests."""
    results = []
    errors = []

    for i, handle in enumerate(handles):
        handle = handle.strip().lstrip("@").lower()
        if not handle:
            continue

        result = scrape_handle(handle)
        results.append(result)

        if result.get("status") not in ("ok", "private"):
            errors.append(f"@{handle}: {result.get('status')} — {result.get('message', '')}")

        if result.get("status") == "rate_limited":
            # Back off on rate limit
            time.sleep(30)
        elif i < len(handles) - 1:
            time.sleep(BATCH_DELAY)

    return {
        "status": "ok",
        "results": results,
        "errors": errors,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape Instagram engagement via public API")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--handle", help="Single Instagram handle")
    group.add_argument("--handles", help="Comma-separated Instagram handles")
    group.add_argument("--file", help="File with one handle per line")
    args = parser.parse_args()

    if args.handle:
        handles = [args.handle]
    elif args.handles:
        handles = [h.strip() for h in args.handles.split(",") if h.strip()]
    else:
        with open(args.file) as f:
            handles = [line.strip() for line in f if line.strip()]

    result = scrape_batch(handles)
    print(json.dumps(result, indent=2))

    if result.get("status") == "error":
        sys.exit(1)


if __name__ == "__main__":
    main()
