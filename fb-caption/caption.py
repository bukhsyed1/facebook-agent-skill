#!/usr/bin/env python3
"""
caption.py - lint a Facebook caption and show exactly what the feed shows
before "See more".

Facebook folds a caption at roughly 125 characters on mobile and 477 on
desktop (observed figures from counter sites, 2026; Meta publishes no fold
number), or at the first line break, whichever comes first. This linter
defaults to the mobile fold (125), because most of the audience reads on a
phone. Change it with --truncate if you want to test the desktop fold.

Two limits apply, for two routes: the CLI (facebook-cli `pages posts create`
/ `pages drafts create`) caps Page post text at 1,024 characters - the only
hard number that governs anything posted through the CLI, and the one this
linter enforces. The in-app figure printed in every 2026 guide, 63,206
characters, traces to a 2011 TechRadar report; Meta's own Help Center and
Graph API Page Feed reference state no maximum. Treat 63,206 as the guides'
number, not a Meta rule - the linter does not enforce it.

Facebook publishes NO hard hashtag cap (unlike TikTok, which enforces 5).
The only quasi-official figure is Meta's Facebook for Creators FAQ (Oct
2025): content with no more than 5 hashtags performs best. Guide consensus
is 1-3 per standard post, 2-5 per post, up to 5 for Reels - all guides,
conflicting. So this linter WARNS above 5; it does not FAIL.

The highest-stakes rule is the 2-link Meta One cap (Meta Help Center,
"About links in organic Facebook Page posts and comments"): affected Pages
can include links in up to 2 organic posts or comments per month without a
subscription; links in comments count too. Essential $14.99/mo = still 2;
Advanced $49.99 = 8; Expert $149.99 = 20; Max $499.99 = unlimited. The cap
"may not apply to all Pages" (rollout in waves). So a caption must never
contain a link, and must never PROMISE one ("link in bio", "link in the
first comment", "link below") unless that month's link budget has been
checked and the link is actually going in that post. The linter FAILs both.

Usage
  python3 caption.py caption.txt
  python3 caption.py caption.txt --keywords "dark fantasy,talia ash hard rock"
  pbpaste | python3 caption.py -
  python3 caption.py caption.txt --json
"""

import argparse
import json
import re
import sys
import textwrap

LIMIT = 1024             # facebook-cli Page post text cap (`pages posts
                         # create` / `pages drafts create`). The only hard
                         # number that governs CLI posting. In-app: the
                         # 63,206 figure is guides-only (2011 TechRadar
                         # origin); Meta publishes no post maximum.
TRUNCATE = 125           # Roughly where mobile Feed cuts to "See more".
                         # Observed ~125 mobile / ~477 desktop, device-
                         # dependent, NOT an official spec. A first line
                         # break folds the caption even earlier.
HASHTAG_WARN = 5         # No hard cap on Facebook. Meta's Creators FAQ
                         # (Oct 2025): no more than 5 performs best.
                         # Guide consensus 1-3 / 2-5 / up to 5, conflicting.
                         # Warn above 5; never fail on count alone.

HASHTAG_RE = re.compile(r"(?:^|\s)(#[A-Za-z0-9_]+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app)/\S*",
                     re.IGNORECASE)
LINK_PROMISE_RE = re.compile(
    r"(?i)\blink in (?:my |the )?(?:bio|first comment|comments|comment below|link below)"
    r"|\blink below\b|\blink in (?:the )?description\b"
    r"|\bcheck the (?:first )?comment for the link\b"
    r"|\bswipe up\b|\btap the link\b")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
CONCRETE_RE = re.compile(r"\$\s?\d|\b\d[\d,.]*\b|(?<!^)\b[A-Z][a-z]{2,}\b", re.MULTILINE)

ASKS = [
    (re.compile(r"(?i)\bcomment (?:the word |\")?[A-Z0-9]{2,}\b"), "comment a keyword"),
    (re.compile(r"(?i)\b(?:dm|message) (?:me|us|the page)\b"), "DM the Page"),
    (re.compile(r"(?i)\bsave (?:this|it)\b"), "save this"),
    (re.compile(r"(?i)\bshare (?:this|it)\b"), "share this"),
    (re.compile(r"(?i)\bfollow (?:me|us|for)\b"), "follow"),
    (re.compile(r"(?i)\b(?:swipe|tap) (?:through|left|right|for|to)\b"), "swipe or tap"),
    (re.compile(r"(?i)\btell me\b|\bwhat would you\b|\bwhich one\b"), "answer a question"),
]

FILLER_TAGS = {"#viral", "#fyp", "#foryou", "#foryoupage", "#trending"}


def visible_window(text, cut):
    """What the feed shows. Facebook cuts at ~125 characters on mobile
    (~477 desktop), or at the first line break, whichever comes first -
    so this does too."""
    flat = text.strip()
    break_at = flat.find("\n")
    if 0 <= break_at < cut:
        return flat[:break_at]
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  WHAT THE FEED SHOWS", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "See more" if truncated else "(whole caption fits)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    link_promises = LINK_PROMISE_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut or "\n" in stripped[:cut]
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add("LENGTH", "FAIL" if chars > LIMIT else "PASS",
        f"{chars} / {LIMIT} characters (CLI Page post cap)"
        + (f", {chars - LIMIT} over - shorten it, split it, or post it by hand "
           f"(in-app limit is unverified; 63,206 is a guides-only figure)"
           if chars > LIMIT else ""))

    if not first_line:
        add("FIRST LINE", "FAIL", "the caption opens on a blank line")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("FIRST LINE", "FAIL",
            "opens on a hashtag or a mention, which is the one position worth a sentence")
    elif len(first_line) > cut:
        add("FIRST LINE", "WARN",
            f"{len(first_line)} characters, so it gets cut at ~{cut} mid-thought on mobile. "
            "Fine if the cut is a cliffhanger, bad if it is a subordinate clause")
    else:
        add("FIRST LINE", "PASS", f"{len(first_line)} characters, lands whole")

    add("HOOK IS CONCRETE", "PASS" if CONCRETE_RE.search(window) else "WARN",
        f"{len(CONCRETE_RE.findall(window))} number(s) or name(s) in the visible window"
        + ("" if CONCRETE_RE.search(window) else " - nothing checkable before the tap"))

    if len(tags) > HASHTAG_WARN:
        add("HASHTAGS", "WARN", f"{len(tags)} tags, over the quasi-official "
                                f"figure of {HASHTAG_WARN} (Creators FAQ: no more than 5 "
                                "performs best). No hard cap on Facebook, so this is "
                                "guidance, not a block - but long tag blocks read as spam")
    elif filler:
        add("HASHTAGS", "WARN", f"{len(tags)} tags, {len(filler)} of them generic "
                                f"({', '.join(filler[:3])}). Those describe nothing")
    else:
        add("HASHTAGS", "PASS", f"{len(tags)} tag(s)" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("TAG PLACEMENT", "PASS", "no tags to place")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("TAG PLACEMENT", "WARN", "a hashtag is inside the visible window, "
                                     "spending feed space on a label")
    else:
        add("TAG PLACEMENT", "PASS", "tags are below the fold")

    if links:
        add("LINKS", "FAIL", f"{len(links)} link(s) in the caption. A link in a Page "
                             "post or comment spends one of the month's 2 Meta One "
                             "slots (affected Pages; Essential $14.99 still 2, "
                             "Advanced $49.99 = 8). Never put a raw URL in a caption - "
                             "it is not clickable in Feed, and it spends the budget")
    elif link_promises:
        add("LINKS", "FAIL", "the caption promises a link ("
                             f"{', '.join(p.strip() for p in link_promises[:2])}) "
                             "without one present. A promised link the Page cannot post "
                             "is a broken promise - and the 'link in first comment' "
                             "workaround is dead for capped Pages, since comments "
                             "count toward the 2/month cap. Check the month's budget "
                             "first, then put the link in the post itself")
    else:
        add("LINKS", "PASS", "no links and no link promises in the body")

    if len(asks) == 1:
        add("ONE ASK", "PASS", f"one call to action: {asks[0]}")
    elif not asks:
        add("ONE ASK", "WARN", "no call to action. Decide what this post is for")
    else:
        add("ONE ASK", "WARN", f"{len(asks)} asks ({', '.join(asks)}). "
                               "Two asks is the same as none")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "WARN" if density > 4 else "PASS",
        f"{len(emoji)} emoji, {density:.1f} per 100 characters"
        + (" - reads as decoration" if density > 4 else ""))

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_window = [k for k in found if k.lower() in window.lower()]
        status = "PASS" if not missing else ("WARN" if found else "FAIL")
        add("SEARCH TERMS", status,
            f"{len(found)}/{len(keywords)} present"
            + (f", {len(in_window)} in the visible window" if found else "")
            + (f". Missing: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "FAIL")
    warns = sum(1 for c in checks if c["status"] == "WARN")
    verdict = "FIX" if fails else ("REVIEW" if warns else "READY")

    return {
        "characters": chars, "limit": LIMIT, "truncate_at": cut,
        "visible": window, "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags, "mentions": mentions, "links": links,
        "link_promises": link_promises,
        "emoji": len(emoji), "asks": asks,
        "checks": checks, "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = (f"CAPTION LINT  ·  {a['characters']} / {a['limit']} chars  ·  "
            f"{len(a['hashtags'])} hashtags  ·  {len(a['asks'])} ask(s)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<5} {c['check']:<17} {c['detail']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  VERDICT  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Lint a Facebook caption.")
    ap.add_argument("input", nargs="?", default="-", help="caption file, or - for stdin")
    ap.add_argument("--truncate", type=int, default=TRUNCATE,
                    help=f"characters shown before 'See more' (default {TRUNCATE}, "
                         "observed ~125 mobile / ~477 desktop, device-dependent)")
    ap.add_argument("--keywords", default="", help="comma-separated terms you want to be found for")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","))
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "READY" else 1)


if __name__ == "__main__":
    main()
