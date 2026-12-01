---
name: fb-plan
description: >-
  Build the week on Facebook - what to post, which format, when, and who to
  engage with. Use when the user says "plan my week", "what should I post",
  "content calendar", "I have nothing to post about", or wants a posting
  schedule and an engagement list.
---

# fb-plan

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026).
Where the brief lists a conflict or an unverified claim, this skill says so
rather than picking a side silently.*

The control room. Everything else in this pack executes; this decides what gets
executed. Run it once a week, on the same day.

**Draft for approval only. Nothing in this skill posts, publishes, schedules,
or messages anything.** The plan is a plan; Syed approves each post, and only
then does an approved draft go out — via the CLI where it can, or by hand in
Meta Business Suite / the app where it cannot.

## Input

If `~/.claude/facebook/voice.md`, `swipe.md` and `log.md` exist, read them.
The swipe file is the user's own evidence from `/fb-viral` about which formulas
are landing in their niche right now, and it outranks anything in this file.
The log stops the plan repeating a theme from the last fortnight.

**`voice.md` is pending.** No brand-voice file has been written for the
Nebula Audio Pages yet. Syed wants the voice natural and human, not
computerised; the draft is still open. Do not invent a voice file — write
plain, human copy and flag anything that sounds like a template.

If they do not exist, ask for four things and write them down:

1. What the user sells, and to whom. (Nebula Audio USA: Vexa Vertex — dark
   fantasy / Nordic folk; Talia Ash — dark country / hard rock / dark jazz;
   Marci J Bloom — romantic songs. Main surface: the Nebula Audio Page,
   ID 1078739355327299; also the Vexa Vertex and Talia Ash Pages.)
2. The three or four themes they want to be known for.
3. What actually happened this week: a release, a number, a mistake, a
   thing they built, an argument they had. This is where posts come from.
4. Ten accounts worth being visible to.

## The one rule that shapes every plan

**March 2026 originality update (brief §1, Meta Newsroom, 12 Mar 2026).**
Meta is "committed to prioritizing original content in Facebook Feed and
Reels, while reducing the reach of unoriginal content." Original means
content filmed or produced directly by the creator or owner of the Page.
Re-uploading posts the Page had no role in creating, or making low-value
changes to someone else's content (adding borders, captions, changing speed),
counts as unoriginal and is deprioritised. A Page that keeps posting
primarily unoriginal content "may see their account deemed non-recommendable
and demonetized." Simply reacting, stitching clips together, or narrating
what is already on screen without adding anything meaningful is unoriginal.

For Nebula Audio this is good news and a constraint at once: the label's own
recordings, own videos and own photos are original by definition. Reposting
someone else's clip, a fan edit, or a barely-changed re-upload is not a plan
slot — it is a reach penalty. Every slot in the plan below must be the Page's
own work, or a remix/overlay where an on-screen creator presence adds
something genuinely new.

## What to post

**Cadence — stated honestly, because Meta publishes no number.** There is no
documented daily post limit for a Page (brief §14). Meta's own position is
that it enforces behaviour-based throttles, not a post count: posting at very
high frequencies, posting repetitive content, and link-heavy posting are what
trigger restrictions. Guide figures in circulation — "25 posts/day per Page",
"350 in the scheduling queue" — have no Meta source; do not state them as
Meta rules. Third-party practical advice (not Meta) is 1–2 posts/day as
light, 3–5/day as moderate, spaced at least 20 minutes apart.

Plan **3–5 feed posts a week** as the default, at least two of them Reels,
plus a Story every day (see below). Video is the format that reaches people
who do not follow the Page: since June 2025 every video posted to Facebook is
shared as a Reel, of any length or orientation in the app. If the user wants
to test higher volume, say so explicitly as a test — and judge it on the
Page's own Insights after two weeks, not on a global benchmark. Do not
present a daily post count as a Meta rule.

**Formats available on a Page** (brief §2–§3):

| format | what it is on Facebook |
| --- | --- |
| **Reel** | every video upload becomes a Reel. In-app: any length or orientation. Via the Reels Publishing API / schedulers: 3–90 seconds, max 30 per 24 hours. Shorter Reels (10–30 s) drive reach; longer (30 s–3 min, 3+ min) drive engagement and community (Meta, June 2025). |
| **Feed post** | text-only (status), single photo, or link post. Text-only posts on a Page cannot have a background (backgrounds are timeline/group only). |
| **Multi-photo post** | 2–10 photos in one post, shown as a swipeable carousel-style album/grid, one link for the whole post, no per-card headlines or links. See `/fb-carousel` — the maximum is conflicted (80 vs 20 vs 10 vs no cap, brief conflict 14). |
| **Story** | 24 hours, then gone unless archived / saved. See `/fb-story`. |
| **Live** | a live video; a Page can go Live. Plan it only when there is a real event — a listening session, a Q&A, a studio moment. |

**Hashtags:** there is **no TikTok-style 5-hashtag cap on Facebook** — Meta
publishes no hard cap and no recommended number (brief §8). The only
quasi-official figure is Meta's Facebook for Creators FAQ (Oct 2025): content
with no more than 5 hashtags performs best. Guide consensus is 1–3 per
standard post, 2–5 per post, up to 5 for Reels — all guides, conflicting
(brief conflict 21). Practical default: 1–3 specific, relevant tags, on their
own line at the bottom. Hashtags are labels that make a post findable, not a
reach lever; they appear on neither Meta's Feed ranking-signal list nor its
Reels guidance.

**Links — the highest-stakes rule in this pack.** Meta's Help Center article
"About links in organic Facebook Page posts and comments" caps affected Pages
at **2 links in organic posts or comments per month** without a subscription
(brief §3). Comments count too. Meta One tiers: Essential $14.99/mo = still
2; Advanced $49.99 = 8; Expert $149.99 = 20; Max $499.99 = unlimited. The cap
"may not apply to all Pages" — rollout is in waves, and some Pages are capped
and some are not (brief conflict 5). **Do not tell Syed his Page is capped (or
not) without checking the Page itself.** And 98.9% of US Facebook post views
in Q2 2026 had zero external links (Meta Widely Viewed Content Report) — link
posts are a reach-poor format even before the cap. Plan at most 2 link posts
a month, spend them on the release that matters, and never promise a link in
a caption (see `/fb-caption`). The "link in first comment" workaround is
conflicted — dead for capped Pages, since comments count — and must not be
taught as reliable (brief conflict 4).

**Music warning:** the Page's own recordings are the safest route — Nebula
Audio owns its music. Meta's Music Guidelines: commercial or non-personal use
of music is prohibited unless licensed; a boosted post re-evaluates the same
track under advertising rules and is typically muted or rejected. Meta Sound
Collection tracks are cleared for commercial use on Meta surfaces. Never plan
a post around a chart song the Page does not own or license.

Mix across the week, never two of the same type back to back:

| type | share | job | Facebook-native format |
| --- | --- | --- | --- |
| **Proof** | 1 per week | something that happened, with a number. | Reel. |
| **Teach** | 1 to 2 per week | one thing the listener can do today. | Reel or multi-photo post. |
| **Opinion** | 1 per week | a position that could lose you followers. | Reel (or a text post). |
| **Story** | 1 per fortnight | a scene with a cost. | Reel; a Live can carry it if there is a real event. |
| **Offer** | 1 per fortnight | what you sell, said plainly, no apology. | Reel or multi-photo post — never only a Story, which expires. |

For each slot give: the theme, the specific angle from what actually happened
this week, the format, and the hook formula number from `fb-reel/hooks.json`.
Not a topic, an angle. "Viking folk" is not a plan. "The take we almost threw
away because the vocal cracked on the second chorus — and why it stayed" is a
Reel.

## When to post

**Do not use a global best-times chart. Meta publishes no official best time
to post** (brief §13, conflict 19). All third-party "best time" charts
describe other people's audiences.

Use the Page's own data instead, in this order:

1. `pages inspiration best-time` — the CLI command that recommends when this
   Page should post, from when its audience is most active
   (`ml_fan_activity`) or when its past posts got more views
   (`past_post_performance`). It returns a recommended time, timezone and
   effective window — report all three, and what the recommendation is based
   on.
2. Meta Business Suite → Insights → Audience tab, and the Active-times readout
   shown when scheduling a post ("based on when followers were most active
   over the past 7 days").

Anchor times to the audience's timezone, not the user's, if those differ.

And say this plainly: **the hour matters far less than the first two
seconds.** Facebook distributes Reels over days, not hours, and the March
2026 originality rule means a re-uploaded clip posted at the perfect hour
still loses to an original one posted at a mediocre hour. If the user is
optimising posting times before their hooks work, they are polishing the
wrong thing, and you should say so.

## Stories, every day — and the save route, with a caveat

Stories are daily and are planned separately from feed posts. A Story is a
photo or video visible for **24 hours**, then it disappears from public view
— unless it is saved. Plan 3–5 Story frames a day: behind the scenes, a poll
or question sticker, a repost of the day's Reel, a raw reaction. See
`/fb-story` for the frame-by-frame shape.

**The save route is unverified for Pages.** Facebook's Help Center documents
Story Highlights for personal profiles: Highlights keep Stories on the
profile after 24 hours, built from the Story archive. One guide says Pages
can create and manage Highlights in Meta Business Suite; no Meta page
confirming Page Highlights was found (brief §4, conflict 7). Do not plan a
Page Highlights row as if it were confirmed. What is confirmed for Pages: a
Story archive toggle exists (Page → three-dot menu below the cover photo →
Story Archive → gear icon), and when it is on, Page Stories are saved to the
archive after 24 hours. Plan the weekly sweep as: archive on, best Stories
kept in the archive, and — once Page Highlights are verified in the app —
swept into named groups (Releases, Behind the scenes, Live, About). A Story
that never reaches the archive is a nudge; a Story saved is a permanent asset.

## Scheduling

Two routes, two near-ends — state both (brief §7, conflict 9):

- **Meta Business Suite:** a Page post can be scheduled **20 minutes to 29
  days** ahead, in the scheduler's current timezone. Posts, Reels and Stories
  can be scheduled there. Manage them in Business Suite → Planner or Content
  → Posts & reels → Scheduled.
- **CLI (`pages posts create` / `pages drafts publish`):** **10 minutes to
  29 days** ahead. The far end matches Business Suite; the near end is 10
  minutes, not 20. Reschedule/cancel only for scheduled posts more than 5
  minutes from publishing.
- **Conflicting windows from Meta's own developer pages:** the Pages API
  guide says 10 minutes to 30 days; the Graph API Page Feed reference (v26.0)
  says 10 minutes to 75 days. These are API limits for apps, not the Business
  Suite scheduler. For hand scheduling use 29 days. A Meta One
  Advanced/Expert/Max plan stretches scheduling to 365 days, mobile only.

Practical rule for this plan: schedule no further out than **29 days**, and
note the edit conflict — Meta's mobile help page says change a scheduled post
by deleting and recreating it; the desktop Planner offers Edit/Reschedule
(brief conflict 10). Prefer the desktop Planner for edits.

**What the CLI can do here, and what it cannot** (Tool reality — see below):
drafts can be created, edited, published and scheduled via the CLI, but only
after Syed approves the exact text and media on an approval card. Stories
cannot be scheduled via the CLI at all. Nothing in this skill schedules or
posts anything; the user (or their scheduler) does that, and the plan is a
plan.

## The engagement round, which is not optional

20 minutes a day, before posting, not after. Build a list of 10:

- **5 reach** - accounts with an audience the user wants, where a good comment
  gets seen. Comment early, before the thread is 200 deep.
- **3 peers** - same size, same field. This is the group that reciprocates.
- **2 buyers** - people who could actually buy. Comment for weeks before any
  DM, and never pitch in a comment.

Hand the list to `/fb-comment`. Facebook publishes no numeric rate limit for
comments; spam, fake engagement and automation are prohibited under Community
Standards, and Meta's spam rule has no safe-harbour number — "very high
frequencies" is the test, and restrictions can apply at lower frequencies when
other spam signals are present (brief §14). So the list is ten *different*
comments, not one pasted ten times.

**Pinned comments are real on Facebook** — unlike TikTok, where feed-video
pinning is unreliable. A Page admin can pin one comment per post (pinning
another replaces it); hover the comment → three dots → "Pin comment"
(desktop), or press-and-hold → "Pin comment" (mobile). Use it: pin the
comment that carries the ask, the release date, or the question. Note the
CLI cannot pin anything — pinning is manual in the app (see Tool reality).

## Tool reality

Facebook **has** a working CLI in this workspace, unlike TikTok. That changes
what this skill can hand off — but not the draft-for-approval rule.

What the CLI (`/opt/hatch/bin/facebook-cli`, JSON out) can do for planning
and publishing (connector doc + brief §17):

- `pages list` / `pages info` — the Pages Syed manages (Nebula Audio,
  Vexa Vertex, Talia Ash). `pages inspiration best-time` — the Page's own
  best time to post. `pages inspiration content-ideas`, `trending-topics`,
  `trending-audio`, `niche` — ideas, trends and top creators in the Page's
  niche, from Facebook's data.
- `pages account-insights` and `pages posts list` / `pages posts get` —
  what actually worked: views, unique viewers, engagement, clicks, video
  watch time, retention, views by country / follower status / traffic source.
  Use these to judge the plan after two weeks, not a global benchmark.
- `pages drafts create/show/edit/publish/delete` and `pages posts create`
  (publish or schedule, 10 min–29 days), `pages posts reschedule`,
  `pages posts cancel-schedule` — the execution route for an approved plan.
  Page post text via the CLI is capped at **1,024 characters**; up to 80
  files per post (static PNG/JPEG up to 10 MiB, or MP4); a Page post whose
  only media is one MP4 publishes as a Reel.
- `pages stories list/get` — read the Page's live Stories and view counts.
  `pages stories create` — photo-only, no video, no scheduling (see
  `/fb-story`).

What it cannot do — route to the app / Meta Business Suite instead:

- No Messenger / DM commands at all. No comment-to-DM automation.
- No editing of published posts or comments (drafts can be edited before
  publishing). No deletion of posts.
- **No pinning** — no command pins a post or a comment.
- No Page profile management: cannot change Page name, bio/intro, profile
  photo, cover photo, CTA button, category, or verification status.
- No Story video, no Story scheduling, no Reel cover selection, no A/B
  testing, no boosting/ads, no Group posting via API.
- No hashtag search/analytics beyond `top_hashtag_count` in
  account-insights.

Every CLI write shows Syed an approval card first. **This skill drafts for
approval only and never executes a write.** When the plan is approved, name
the exact command — never run it without approval.

## Output

```
WEEK OF DEC 7

MON  engage only  (20 min, list below)
TUE  7:30pm  REEL      PROOF    #5  Time Collapse   - the take we almost threw away
WED  stories only + engage
THU  7:00pm  PHOTO     TEACH    Job B caption       - the 4-slide mix breakdown
FRI  7:30pm  REEL      OPINION  #2  Negative Command - stop releasing singles with no video
SAT  -
SUN  6:00pm  REEL      STORY    #21 Mid-Sentence    - the night the vocal cracked

LINKS  0 of 2 used this month. Next link post: Dec 12, Ashen Liturgy pre-save.
STORIES  every day, 3 to 5 frames, poll on Thursday.
         Weekly sweep: archive on; best Stories kept for Highlights once
         Page Highlights are verified in the app.

ENGAGE  (5 reach / 3 peers / 2 buyers)
  ...

Say "write Tuesday" and I will draft it.
```

Times above are placeholders — replace them with the Page's own
`pages inspiration best-time` recommendation, and say so in the plan. Write
the plan to `~/.claude/facebook/plan.md` so the other skills can read it.
Nothing is scheduled or posted anywhere. This is a plan and the user runs it.

## Facebook corrections vs the TikTok pack

- **No 5-hashtag cap.** TikTok enforces 5; Facebook publishes no cap. The
  only quasi-official figure is "no more than 5 performs best" (Creators FAQ).
- **Caption limits differ.** TikTok's safe number is 2,200 (API). Facebook's
  in-app figure is unverified (63,206 is a guides' number, no Meta source);
  the CLI Page-post cap is 1,024 characters — that is the number the linter
  enforces (see `/fb-caption`).
- **Scheduling windows differ.** TikTok: 10 vs 30 days, unresolved. Facebook:
  29 days (Business Suite) vs 30 vs 75 days (API pages) — state the conflict.
- **Pinned comments work on Facebook** (one per post, Page-admin only).
  TikTok feed-video pinning is unreliable; do not carry that warning over.
- **Stories save route is unverified for Pages.** TikTok Highlights are
  documented; Facebook Page Highlights are not. Say so, do not assume.
- **The link rule is new and Facebook-only.** TikTok has no 2-link monthly
  cap; Facebook does (for affected Pages). Never plan a link post without
  counting it against the month.
