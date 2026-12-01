---
name: fb-carousel
description: >-
  Build a Facebook multi-photo post - the cover that earns the swipe,
  slide-by-slide copy, and the 1080x1080 files to upload. Use when the user
  says "carousel", "slides", "swipe post", "photo post", "multi-photo",
  "turn this into a carousel", or has a list-shaped or step-shaped idea that
  would die as a single image.
---

# fb-carousel

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026).
Where the brief lists a conflict or an unverified claim, this skill says so
rather than picking a side silently.*

A Facebook multi-photo post is a swipeable post of still images: viewers swipe
at their own pace through photos Facebook arranges as a carousel-style
album/grid, with **one link for the whole post, no per-card headlines or
links**. It is the format for an idea that needs to be re-read, not watched.

**Do not conflate it with a link carousel.** A link carousel is a different
thing: a multi-link post built from child attachments, at least 2 links and at
most 5 cards (up to 10 with `multi_share_optimized`, displaying the top 5),
built in Meta Ads Manager and published as an organic Page post — with
per-card headlines (40 characters each). If the idea needs a different link
per card, that is a link carousel, not this skill. This skill builds the
organic multi-photo post: one post, one link at most, no per-card links
(brief §3).

**Draft for approval only. Nothing in this skill posts, publishes, or uploads
anything.** The files are drafts; Syed approves the copy, and only then does
anything go out — via the CLI where it can, or by hand in Meta Business Suite
/ the app where it cannot.

## Tool reality

Facebook **has** a working CLI in this workspace, unlike TikTok. That changes
the execution route — but not the draft-for-approval rule.

What the CLI (`/opt/hatch/bin/facebook-cli`, JSON out) can do for a
multi-photo post (connector doc + brief §17):

- `pages drafts create --page-id <id> --text '<exact text, up to 1,024
  characters>' --file <photo> [--file <photo> ...]` — save the multi-photo
  post as a draft without publishing it, so Syed or another Page admin can
  review it first. **Up to 80 files per post** (static PNG/JPEG up to 10 MiB,
  or MP4), in post order. Per-file media captions via `--media-caption
  '<1-based file index>=<caption>'`.
- `pages drafts publish --page-id <id> --draft-id <id> --privacy PUBLIC
  [--scheduled-publish-time <Unix seconds, 10 minutes to 29 days ahead>]` —
  publish or schedule the saved draft as it is. The approval card shows the
  draft's full text and media.
- `pages posts create` — publish or schedule directly, without a draft, when
  Syed already has the final text and media. Same caps.
- `pages drafts edit` — change a draft's text, attachments or captions before
  publishing. Published posts cannot be edited via the CLI.

What it cannot do: edit a published post; delete a post; pin a post or a
comment; choose a Reel cover; A/B test. Anything else is manual by the user
in Meta Business Suite / the app. **Every CLI write shows Syed an approval
card first. This skill drafts for approval only and never executes a write.**
When the copy is approved, name the exact command — never run it without
approval.

## Specs, grounded — including the conflicts

- **How many photos: conflicted — 80 vs 20 vs 10 vs no cap (brief
  conflict 14).** Repurpose / CopyProgramming say 80; PublishQ says 20;
  Preflight / Viraly say 10; SpeedRun Social, reading Meta's own references,
  says Meta publishes no cap on photos in a multi-photo post and the only
  stated count is 1,000 per album. The **2–10 figure is solid for the
  carousel-style layout**; beyond 10, counts diverge by route and are
  unverified. The CLI accepts up to 80 files per post — that is the CLI's
  limit, not Facebook's. Practical rule: build 6–10 slides. The cap is not
  the plan; a 35-slide post is a book nobody finishes.
- **Formats and size:** a photo published through the Graph API cannot exceed
  **10 MB**; Meta's Help Center recommends staying under 15 MB; for PNG,
  Meta recommends not exceeding **1 MB** or the image may appear pixelated.
  Accepted types: .jpeg, .bmp, .png, .gif, .tiff (brief §3). The CLI accepts
  static PNG/JPEG up to 10 MiB per file.
- **Image size:** the only feed-image size Meta publishes in the brief is the
  link-carousel spec — **1080×1080 px, 1:1**, JPG/PNG up to 30 MB (brief §3).
  Build the slides at **1080×1080 (1:1)**. Do not build at TikTok's 1080×1920
  (9:16): that is the Reel / Story size on Facebook, not the multi-photo
  size, and a vertical slide in a feed album crops awkwardly in the grid.
- **Caption:** write it with `/fb-caption`. The caption is Job B — the cover
  has already used its six words, so the caption is doing work here. The CLI
  text cap is **1,024 characters**; run the caption through `caption.py` in
  `/fb-caption`. Three hashtags at most is the practical default; there is no
  hard cap on Facebook (see `/fb-caption`).
- **Cover:** the first photo is the cover — the frame that earns the swipe.
  There is no separate cover picker for a multi-photo post, and no official
  Meta page stating a cover can be changed after posting (brief §2, conflict
  22, for Reels; the same caution applies here). Get the first slide right
  before it goes out.
- **Music:** standard feed posts have no built-in music sticker — use Sound
  Collection tracks edited in beforehand, or the label's own recordings
  (brief §15). Do not plan a multi-photo post around a chart song the Page
  does not own or license.
- **One link for the whole post.** A multi-photo post takes one link, and that
  link spends one of the month's 2 Meta One slots (for affected Pages — see
  `/fb-caption`). Never promise a link in the caption; never put a different
  link per slide. If the idea needs per-card links, it is a link carousel —
  say so and stop.

## When to use it instead of a Reel

Use a multi-photo post when the idea has **sequence and needs to be re-read**:
steps, a framework with parts, a before and after, a list worth
screenshotting. Use a Reel when the idea has motion, a face, or a payoff that
has to be seen happening.

If the idea is one claim, it is neither. Hand it to `/fb-reel` and say so.

## Structure

6 to 10 slides. Under 5 and the swipe never starts.

```
1         COVER     the hook. 6 words or fewer, at a size that is legible in
                    the feed at thumbnail. One line of promise under it.
2         THE STAKE why this matters, in one sentence. This slide is also a
                    second cover, so it cannot be setup.
3 to N    ONE IDEA PER SLIDE. A headline of 3 to 7 words, at most 25 words
                    under it. If a slide needs a paragraph, it is two slides.
N+1       RECAP     the whole thing as a list. This is the screenshot slide.
LAST      CTA       one action. Save, comment a keyword, or follow. One.
```

## Slide copy rules

- **The cover is 80% of the result.** Six words. Big. Nothing on the deck saves
  a cover nobody swipes.
- **Number the slides** (3/8). Completion goes up when people can see the end.
- **No slide is a paragraph.** If it cannot be said in 25 words, split it.
- **The recap slide is the one people screenshot and send.** Sends are the
  strongest signal you can earn. Make it standalone and readable with no
  context.
- **The handle on every slide**, small, bottom corner. Screenshots travel
  without you.
- **Alt text on the cover at minimum.** It is read by screen readers. The CLI
  takes per-file media captions (`--media-caption '1=<caption>'`).
- **Originality, in the slides too.** The March 2026 originality update
  deprioritises duplicative or low-value-edited re-uploads (brief §1). A
  carousel that is someone else's deck with a new cover is not a plan slot.
  Build the Page's own words, own photos, own art.

## Building the files

Build for a Facebook multi-photo post at **1080×1080 (1:1)** — not TikTok's
1080×1920 (9:16), and not Instagram's 1080×1350 (4:5). Build it as HTML and
print each slide:

```bash
# one <section> per slide, 1080x1080, page-break-after: always
# then Chrome headless --print-to-pdf, or any HTML-to-image you already use
```

Write the HTML with `width:1080px; height:1080px`, a single accent colour, and
type no smaller than 32px, because this is read on a phone at a third of its
real size. If the project has a brand skill or a design system, use it and do
not invent a palette. Export JPG or PNG; keep each image under 10 MiB (and
PNGs under 1 MB where possible, or they may appear pixelated — brief §3).

## Output

The slide-by-slide copy first, as a numbered list the user can read in ten
seconds and edit before anything is rendered. Then the **caption**, which for
a multi-photo post is Job B in `/fb-caption`: the caption is doing work here,
because the cover has already used its six words. One to three hashtags, no
hard cap — run the caption through `caption.py` in `/fb-caption`.

Run both through `/fb-humanizer`. Build the files only after the user approves
the copy. (Voice note: no `voice.md` exists yet for the Nebula Audio Pages —
Syed wants the voice natural/human, not computerised; the draft is still
open. Do not invent a voice file.)

```
CAROUSEL  ·  8 slides  ·  Facebook multi-photo post, 1080x1080

1  COVER   THE TAKE WE ALMOST THREW AWAY
           One line I now put in every session.
2  STAKE   I approved the mix. The vocal cracked nine days later.
3          WHAT IT SAYS
           Keep the crack. It is the honest part.
...
7  RECAP   All four lines, in order.
8  CTA     Comment LITURGY and I will send the full story.

Caption: Job B, hook in line 1, one ask, 2 tags.
```

Nothing is uploaded. The user posts it — or, once approved, it goes out via
`pages drafts create` with the exact text and files, after the approval card.

## Facebook corrections vs the TikTok pack

- **Slide count is conflicted, not 2–35.** TikTok photo mode is 2–35 photos,
  documented. Facebook multi-photo max is 80 vs 20 vs 10 vs no cap — say so.
- **Slide size is 1080×1080 (1:1), not 1080×1920.** TikTok builds vertical;
  Facebook multi-photo builds square.
- **One link for the whole post, no per-card links.** TikTok photo posts have
  no per-slide links either — but on Facebook the link carousel is a separate,
  adjacent format that is easy to confuse with this one. Name the difference.
- **Caption cap is 1,024 via the CLI**, not TikTok's 2,200 (API). No hard
  hashtag cap on Facebook.
