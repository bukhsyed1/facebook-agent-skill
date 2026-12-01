---
name: fb-audit
description: >-
  Post-mortem on what the user has already posted - which Facebook posts
  actually worked, why, and what to stop making. Use when the user pastes
  their Meta Business Suite insights or past posts and asks "what's working",
  "why did this flop", "read my analytics", "audit my content", or wants to
  know what to do more of.
---

# fb-audit

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026).
Where the brief lists a conflict or an unverified claim, this skill says so
rather than picking a side silently.*

The only honest source of what works for a Page is that Page. Every rule in
every Facebook guide, including the ones in this pack, is a prior. The Page's
own last 30 posts are the evidence.

**Standing rule: draft for approval only.** This skill analyses. It never
posts, publishes, schedules, edits, or messages anything. Nothing goes out
without Syed's explicit approval each time.

## Input

Ask for whichever the user has:

- Meta Business Suite Insights per post: Views, Viewers, Reactions,
  Comments, Shares, Saves, Total clicks, video watch time, retention, new
  follows, and the views-by-follower-status / views-by-traffic-source split.
  Screenshots are fine; exports from Business Suite are better.
- Or the retention graph for their best and worst recent posts. This one
  screenshot is worth more than the rest combined.
- Or just the posts and their view counts, which is enough for a first pass.

Also read `~/.claude/facebook/log.md` if it exists, since it records which
hook formula each post used. If `~/.claude/facebook/voice.md` exists, read
it too — but no brand-voice file exists yet, so do not invent one. Syed
wants the voice natural/human, not computerized; the draft is still open.

The Pages in scope are Nebula Audio (ID 1078739355327299), plus the Vexa
Vertex and Talia Ash Pages. Page behaviour, not personal-profile behaviour,
is what this skill audits.

## Tool reality

Facebook **has** a working CLI in this workspace, unlike TikTok — but it is
a read-and-draft tool, not a publisher for this skill:

- `pages account-insights` reads whole-Page metrics over LAST_7D / 14D /
  28D / 90D (`/opt/hatch/bin/facebook-cli pages account-insights --page-id
  '<page_id>'`).
- `pages posts list` returns the Page's posts in batches of up to 10,
  cursor-paged — follow the returned cursor before ranking posts or summing
  a window, and say which posts you read if you stop early. `pages posts
  get` reads up to 10 known posts with lifetime metrics.
- `pages inspiration` gives best time to post, content ideas, trends,
  trending audio, and top posts/creators in the Page's niche — for
  comparison, not as a verdict on the Page's own posts.

What the CLI **cannot** do for an audit: no Messenger/DM data at all; no
pinning; no editing of published posts or comments; no Page profile
management (name, bio, photo, cover, CTA button, verification); no Story
video; no boosting/ads. Anything the CLI cannot read comes from Meta
Business Suite or the app, supplied by the user as screenshots or exports.

Business Suite Insights is the analytics tool that replaced the original
Facebook Insights in 2021; the old Insights tab was fully deprecated in
November 2023 (brief §13). Do not send the user to Creator Studio — it was
retired in 2024.

## What to actually measure

Raw views is the least useful number on the page. Follower count and past
performance are not direct ranking factors on any platform's own account of
its feed, so a view count mostly tells you how big the Page already is. Use
Meta Business Suite / Page insights metric names, exactly as Meta labels
them, and compute these instead, showing the working:

| metric | how | what it tells you |
| --- | --- | --- |
| **Outlier multiple** | Post Views / the Page's own median Views | whether this was a real hit or a normal day |
| **Non-follower share of views** | views by follower status / views by traffic source (`pages posts list` fields) | whether it travelled beyond people who already follow |
| **Hold / retention** | video retention graph drop-off in the first seconds; video average percentage viewed; video completion rate; video effective watch rate | whether the hook worked. This is the hook's grade. There is no native "hold at 3s" field — read it off the retention graph. |
| **Average watch time** | video average watch time, straight from post insights | whether the middle worked |
| **1-minute video views** | straight from post insights | whether people stayed past a minute |
| **Shares per view** | Shares / Views (share breakdown and private shares are separate fields — say which you used) | the strongest single signal you can earn. A share is a person putting their name on it. |
| **Follows per view** | net follows / Views (net_follows field) | whether the post converted attention into followers |
| **Saves per view** | Saves / Views | whether people wanted it back later |
| **Link clicks per view** | link_clicks / Views — for link posts only | whether the link earned its reach cost (see below) |
| **Negative feedback** | negative_feedback field | whether the post annoyed people enough to hide or report it |

Rank by outlier multiple and shares per view, not views. A post with 4,000
views and 90 shares beat the one with 60,000 views and 11.

Two things Page insights do **not** give you as native numbers, so do not
ask the user for them as native numbers: **engagement rate is not a
Meta-native metric** — it is calculated by the user (interactions ÷ views
or followers) (brief §13). And **Views vs Viewers are different things** —
see the rename note below. Compare posts of similar age and from the same
window (LAST_7D / 14D / 28D / 90D); a post from yesterday and a post from
two months ago are not comparable.

### The Reach → Viewers rename — stated honestly, not settled

In June 2026 Meta reportedly replaced several legacy metrics with updated
equivalents: Reach → Viewers (unique accounts that saw content),
Impressions → Views (total times content was displayed). That is reported
by ContentStudio; **no Meta announcement page for the rename was found**
(brief §13, Conflicts item 17). The CLI's metric names (`views`,
`unique_viewers`) match the new naming, which is weak corroboration, not
confirmation. So: use the names Business Suite or the CLI actually shows
you right now, quote them verbatim, and never silently translate an old
"Reach" number into a new "Viewers" number or vice versa. If the user
shows you a screenshot labelled Reach, call it Reach; if the CLI returns
unique_viewers, call it Viewers. Numbers on dashboards may look different
from earlier in the year even if performance has not changed.

## Then find the pattern

With the top five and bottom five side by side, look for what separates
them, and be willing to conclude something the user will not like:

- **Hold / retention in the first seconds.** If the top and bottom differ
  here, it is the hook and nothing else, and everything downstream is a
  distraction. Practitioner consensus is hook in the first 2–3 seconds, no
  logo intro (brief §2); Meta's own guidance is A/B-test the hook (first
  three seconds), the cover, and the caption.
- **Hook formula.** Which ids from `fb-reel/hooks.json` are in the top five?
- **Format.** Reel, photo, multi-photo, text-only, link post. These are
  different formats with different baselines — do not rank a link post
  against a Reel as if they were the same thing (see below).
- **Length.** Group Reels into under 15s, 15 to 30s, 30 to 60s, over 60s.
  Note Meta's own guidance, not a cap: shorter Reels (10–30s) drive reach,
  longer Reels (30s–3min, 3min+) drive engagement and community (brief §2).
  Since June 2025 every video posted to Facebook is shared as a Reel, with
  no length restriction in the app — but via the API the limit is 3–90
  seconds (brief §2, Conflicts item 1), so note the route before blaming
  length.
- **Theme.** Vexa Vertex dark fantasy / Nordic folk, Talia Ash dark
  country / hard rock / dark jazz, Marci J Bloom romantic songs — which
  artist and lane is in the top five?
- **Originality.** Under Meta's March 2026 originality update, reposts and
  re-uploads of content the Page had no role in creating are deprioritised
  in Feed and Reels, and a Page posting primarily unoriginal content can be
  deemed non-recommendable and demonetised (Meta Newsroom, 12 Mar 2026,
  brief §1). If a flop is a repost, a duplicate, or a near-duplicate of an
  earlier post, flag originality as a possible cause before blaming the
  hook — and check whether the Page has been re-posting the same clip
  across days.
- **Whether the user replied to comments in the first hour.**
- **Day and time.** Check this **last** and only if the others show nothing.
  It is almost never the cause and it is where people want it to be.

State the finding as a claim with the evidence attached, and say how
confident it is. With 30 posts you can see a pattern. With 6 you cannot,
and saying so is better than inventing one.

## The distinction that saves people months

**A post that gets views and no follows is not a failed post, it is a Page
problem.** A post that gets no views is a hook problem. Separate the two
before recommending anything. If non-follower share of views is high and
follows per view is low, stop rewriting hooks and go to `/fb-profile`
(Page optimisation) — and hand the evidence to `/fb-plan` so next week is
built on it.

## What not to build the audit on

- **Do not treat a link post's low reach as a content flop.** Link posts
  are structurally disadvantaged: 98.9% of US Facebook post views in Q2
  2026 had zero external links (Meta Widely Viewed Content Report, brief
  §3), and affected Pages can include links in only 2 organic posts or
  comments per month under the Meta One cap (brief §3). Judge a link post
  on link clicks per view, not on Views — and do **not** state the
  circulating "70–80% less reach" figure as a Meta fact: no primary Meta
  document stating it was found (brief §3, Conflicts item 3).
- **Do not treat a muted sound as a content failure.** If Meta loses the
  rights to a song, or a track is flagged, the Reel is muted — muted Reels
  show a red audio icon on the Page — and it stops being recommended
  (brief §15). Check whether the post's sound is still live before
  concluding the post itself flopped. Nebula Audio's own recordings are the
  safest route here, but even owned audio can be flagged by the automated
  system, so check first.
- **Do not use a single "best time" as an explanation.** Meta publishes no
  official best time to post (brief §13, Conflicts item 19). What exists is
  the Page's own data: Active times when scheduling in Business Suite, the
  Audience tab in Insights, and `pages inspiration best-time` (which says
  whether its recommendation comes from audience activity or past post
  performance). Use those, not a global chart — third-party best-time
  studies contradict each other and none is official.
- **Do not treat a missing pin as a user error.** Pinning a comment works
  on Facebook (one pinned comment per post, Page-admin only, brief §10) —
  but the CLI cannot pin anything, and the pinned-post count on a Page is
  itself unresolved: one at a time is the most consistently reported rule,
  but guides claim 3, 5 or 6, and no official Meta page states a current
  number (brief §6, Conflicts item 6). Verify in the app before teaching a
  number.

## Output

```
AUDIT  ·  31 posts  ·  Jun 12 - Sep 5  ·  median Views 4,100

TOP 5 BY OUTLIER MULTIPLE
  18.2x  #3  Nobody Tells You   74,600 views  62% non-follower  hold@3s 71%  128 shares
   6.4x  #1  Cost Confession    26,300 views  48% non-follower  hold@3s 64%   71 shares
  ...

BOTTOM 5
   0.3x  #11 Numbered            1,200 views   9% non-follower   hold@3s 31%    2 shares
  ...

WHAT THE DATA SAYS
1. Retention in the first seconds is the whole story. Top five average 66%,
   bottom five 33%. Everything else you are worried about is downstream of
   the first two seconds.
2. The posts where you were the one who looked bad: mean 8.1x vs 0.9x for
   everything else. n=5. Strongest signal here and it is not close.
3. Tool listicles get views and nothing else. High reach, no shares, no
   follows. Three of your bottom five.
4. Day of week shows nothing. Your Tuesday and Friday means are inside the
   noise. Stop optimising it.

STOP: listicles.
DO MORE: the ones with a cost you paid and a number attached.
```

Then hand the conclusions to `/fb-plan` so next week is built on the user's
own evidence rather than on defaults, and to `/fb-viral` so the swipe file
gets filtered to the formulas that work for this Page specifically.
