---
name: fb-reel
description: >-
  Write a Facebook Reel from a raw idea - hook options off 26 formulas, the
  spoken script, the on-screen text, and a timed beat sheet - in the user's own
  voice and scored before they shoot it. Use whenever the user wants a Facebook
  Reel, a short-form video script, a hook, a voiceover, "make a Reel about X",
  "what should I say in this video", or is about to record and does not have
  the first line yet.
---

# fb-reel

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026). Where
the brief lists a conflict or an unverified claim, this skill says so rather
than picking a side silently.*

Turns one raw idea into a Facebook Reel that somebody finishes.

Two tools live in this folder and they both actually run. Use them. Do not
eyeball the hook and do not guess at the length.

```bash
python3 hookscore.py hooks.txt              # rank your hook options
python3 hookscore.py --hook "one line"      # score a single one
python3 beats.py script.txt --target 30     # timed beat sheet before you shoot
```

## Tool reality

Facebook **does** have a working CLI in this workspace, unlike TikTok
(`/opt/hatch/bin/facebook-cli` — see
`/opt/hatch/connectors/facebook_cli/CONNECTOR.md` and the
`pages-publishing.md` reference). What it can do for this skill:

- A Page Reel is a Page post with one video: `pages posts create --page-id
  '<page_id>' --text '<up to 1,024 characters>' --file '<MP4>'` publishes
  it, or schedules it with `--scheduled-publish-time` (Unix seconds, 10
  minutes to 29 days ahead). `pages drafts create` with one MP4 saves the
  same Reel as a draft for review first; `pages drafts publish` publishes
  or schedules it later. This is the route for an approved draft — and only
  ever after the user approves the exact text and file.
- `pages posts list` / `pages posts get` read a Page's own published Reels
  with per-post views, watch time, completion and retention, so a Reel can
  be judged on its own numbers after it posts.
- `pages inspiration` gives best time, content ideas, trends, trending
  audio and top posts/creators in the Page's niche.

What it cannot do: choose a Reel cover, run a Reels A/B test, boost or run
ads, edit a published post, pin a post or a comment, post video to Page
Stories, or touch the Page's name, bio, photos, CTA button or verification.
All of that is manual by the user in the app or Meta Business Suite.
**This skill drafts for approval only and never posts anything.** Nothing
goes out — draft, schedule or publish — without the user's explicit approval
each time, and every write shows them an approval card first.

## What Facebook actually rewards — grounded, not guessed

Grounded in `../fb-research/FACEBOOK-RESEARCH-BRIEF.md` (researched 1 Dec
2026).

**The March 2026 originality update is the single most important 2026 rule
for a Page** (Meta Newsroom, "Rewarding Original Creators on Facebook", 12
Mar 2026). Meta is "committed to prioritizing original content in Facebook
Feed and Reels, while reducing the reach of unoriginal content." Original is
"content filmed or produced directly by a creator or owner of a Profile or
Page." Reels that selectively incorporate third-party content (remixes,
overlays) count as original when the focus is an on-screen creator presence
presenting something genuinely new — fresh information, analysis, or
substantial improvements to a storyline. "Simply watching along, reacting
with facial expressions, stitching multiple clips together, or narrating
what's already on screen — without adding anything meaningful — is
considered unoriginal and will likely be deprioritized." "Content that is
duplicative or involves minor edits to another creator's post will be
considered unoriginal and deprioritized" — Meta lists "re-uploading posts
the Page or Profile had no role in creating, or making low-value changes to
someone else's content like adding borders, inserting captions, and changing
the reel's speed." Pages that keep posting primarily unoriginal content
"may see their account deemed non-recommendable and demonetized," with an
appeal route. Meta claims original Reels' views and watch time roughly
doubled in H2 2025 vs H2 2024.

What that means for this skill: **the footage has to be yours.** A hook
that scores 90 on `hookscore.py` but sits on a re-upload, a border, or a
speed-changed clip of somebody else's video is still a deprioritised Reel.
The scorer is a text heuristic, not a view predictor, and it says so in its
own docstring — and it says nothing at all about originality. Shoot it
yourself, or add something genuinely new on screen.

**Ranking, as far as Meta documents it:** Meta's Facebook Reels AI system
card (updated 19 Jun 2026) lists ten predictions that rank Reels, all about
the viewer — how long they will watch, whether they will skip, like, hide
or move on. Meta names signals, not weights, and says the models "and their
input signals are dynamic and they change frequently." The card does not
use the word "original" anywhere; originality comes from the separate March
2026 Newsroom post above. Feed scores about 500 posts per visit, and in Q2
2026, 36.6% of US Feed views came from in-Feed recommendations of accounts
people do not follow (Meta Widely Viewed Content Report). Meta publishes no
numeric ranking weights and no official best time to post. The hook and the
finish are the whole game: a Reel that gets watched to the end, re-watched,
or looped is doing the thing the feed is built to reward. Nothing in here
can promise reach.

**What hurts reach** (Meta's own categories, via 2026 guides): engagement
bait, clickbait, contests and giveaways, unoriginal or repurposed content,
links to low-quality landing pages, exaggerated health claims, and posts
rated false by fact-checkers are kept out of recommendations; engagement
bait, clickbait and low-quality video get reduced distribution in Feed.

## Before you write

1. Read `~/.claude/facebook/voice.md` if it exists. That is the user's
   voice profile: how they talk on camera, what they never say, who they
   are talking to. **It is pending — Syed wants it natural/human, not
   computerized, and the draft is still open.** Until it exists, ask for
   **three of their own Facebook Reels**, transcribe or read them, infer
   the voice, and write the file. A script in the wrong voice is unusable,
   because they have to say it out loud. Do not invent a brand-voice file.
2. Read `hooks.json` in this folder. 26 formulas, each with a template, a
   filled example, the on-screen version, what it is for, and how it gets
   ruined. Four of them are in there because they kept turning up in real
   hooks, not because they completed a pattern. Examples are written for
   Nebula Audio (Vexa Vertex, Talia Ash); the templates and match patterns
   are unchanged from the TikTok pack.
3. If the idea is thin, do not pad it. Ask one batched question: what
   happened, to whom, and what did it cost or return. A Reel needs one
   specific true thing. Get it before writing.
4. If `~/.claude/facebook/swipe.md` exists, read it. `/fb-viral` writes
   that file, and it is the user's own evidence about which formulas are
   working in their niche right now. It beats the defaults in this file.

## The shape

A Reel is decided in the first two seconds and kept by the next five.

```
0:00 - 0:02   HOOK        the claim. Spoken line and on-screen line, written
                          separately. Motion in the first frame, not a static face.
0:02 - 0:07   THE STAKE   why this matters to the person watching. One line.
0:07 - ...    THE BODY    one idea per beat, and the frame changes every beat.
LAST 3s       THE PAYOFF  deliver what the hook promised, then the single ask.
LAST LINE     THE LOOP    echo one word from the hook so the replay lands clean.
```

Length: 15 to 45 seconds is the working range. Since June 2025 every video
posted to Facebook is shared as a Reel and Meta says Reels in the app have
no length or format restriction — "a quick, 30-second vertical clip" or "an
in-depth, 20-minute plus horizontal episode" are both invited. But the
route that matters for anything scheduled or tool-published is narrower:
**the Reels Publishing API caps Reels at 3 to 90 seconds, and at most 30
Reels per 24 hours via the API** — that is the safe cross-route number, and
the CLI route follows it. Meta's own performance guidance, not a cap:
shorter Reels (10 to 30 seconds) drive reach; longer Reels (30 seconds to
3 minutes; 3+ minutes) drive engagement and help build community. The
working range here stays 15 to 45 seconds: reach first, community second.
Under 7 seconds there is barely a video.

Format: vertical 9:16, 1080x1920 recommended, MP4 (H.264; H.265, VP9 and
AV1 also supported via API), 24–60 fps, API minimum 540x960. Meta's Reels
requirements page publishes no organic file-size cap. Do not apply ad
specs to organic Reels — Feed and Marketplace ads cap at 241 minutes and
Stories ads run 1–120 seconds, which is a different thing entirely.

## The loop

**1. Pick three hooks, not one.** Run the idea through `hooks.json`, choose
three formulas that genuinely fit it, and write the spoken line plus the
on-screen line for each. Different formulas, not three rewrites of one.

**2. Score them.** Put the three spoken lines in a file, one per line, and
run `hookscore.py`. Show the user the ranking. If the top one is under 50,
you do not have the hook yet and no amount of editing fixes that.

**3. Write the script** on the winning hook. Plain spoken language, the way
the user actually talks. Contractions. Short lines. No sentence they would
have to rehearse.

**4. Time it.** Run `beats.py script.txt --target {length}`. Fix every
flag: a hook past 3 seconds, any beat over 4 seconds, a run of beats with
nothing concrete in them, no loop. Re-run until it is clean.

**5. Humanize it.** Run the script through `/fb-humanizer` before showing
it. A written-sounding line is obvious the moment someone says it out loud.

**6. Print the block.** The script in a fenced block, the on-screen text as
a separate list with timings, and then:

```
FACEBOOK READY
hook:       #3 Nobody Tells You, scored 86 STRONG
length:     28.4s across 9 beats at 165 wpm
on-screen:  6 cards
humanizer:  4 artefacts stripped, human score 81 PASS
caption:    run /fb-caption next

Reply "yes" to log it, or tell me what to change.
```

**7. Never publish.** This skill produces a script. The user shoots it and
posts it — or approves the exact CLI draft command, which is the only
execution this pack ever names. On "yes", append to
`~/.claude/facebook/log.md` with the date, the hook formula used and the
first line, so `/fb-audit` has a history later.

Scheduling, when they ask: the native route is Meta Business Suite, and the
window is **20 minutes to 29 days ahead** in the scheduler's own time zone.
The CLI route is 10 minutes to 29 days ahead — the near end differs by
route, and that is a **conflict in the sources** (brief §7, conflict 9):
Business Suite says 20 minutes, the Pages API and CLI say 10. Use 20
minutes for hand scheduling, 10 for the CLI, and check in Business Suite at
the time. Editing a scheduled post is also conflicted: Meta's mobile help
page says delete and recreate; the desktop Planner Options menu offers
Edit/Reschedule — possibly a desktop-vs-mobile difference, unresolved.
Rescheduling via CLI (`pages posts reschedule`) only works for scheduled
posts more than 5 minutes from publishing. Meta One Advanced/Expert/Max
stretches scheduling to 365 days, mobile only — not the default.

After it posts: **one pinned comment per post**, Page-admin only — pinning
another replaces it (unlike TikTok, where feed-video pinning is
unreliable). Pinned *posts* on a Page are a conflict: 1 vs 3 vs 5 vs 6
across 2026 guides, no official Meta page stating a current number — do
not teach a number as settled (brief §6, conflict 6). A Reel can also go
out as a Story, but Page Stories via the CLI are photo-only with no
scheduling, and a Story lasts 24 hours. Facebook **does** have Highlights
for personal profiles — but whether Pages can create Highlights is
**unverified**: one guide says Pages can manage Highlights in Business
Suite, no Meta page confirms it (brief §4, conflict 7). Do not write
anywhere that a Page has Highlights until it is verified in Business Suite.

## On-screen text is a separate script

Write it separately, every time. It is read before it is heard.

- **Six words or fewer per card.** It is being read at arm's length by
  someone who is not listening yet.
- **The hook card is up at frame 1**, not after a beat of silence.
- **Keep it inside the safe zone.** Facebook publishes no official
  safe-zone spec, so this is a working rule carried over from the TikTok
  pack, not a Facebook number: on a 1080x1920 frame, nothing above y=230
  or below y=1440, and keep the right ~230 pixels clear. The interface
  sits on top of everything outside that box: the caption, the right-hand
  action rail, the sound attribution. No Facebook grid-crop figure was
  found in the brief — do not quote TikTok's 3:4 grid measurement here.
- **Never put the hook where the caption sits.** That is the bottom of the
  frame and it is covered.
- **Burn in captions for the body.** Most people watch muted first.
  Facebook's editor can generate automatic captions for Reels; proofread
  them — names and brand terms slip.

## Rules that make the difference

- **One idea per Reel.** If the script has two, you have two Reels. Say so.
- **Numbers over adjectives.** "$4,200" beats "a lot". If the user has not
  given a number, ask for one rather than writing around the hole.
- **Cut the intro.** No greeting, no "in this video", no name, no logo
  sting. The video starts at the sentence you would normally reach at
  second six.
- **Change the frame every beat.** A static shot for 8 seconds is where
  people leave, and `beats.py` will flag it.
- **One ask at the end.** Comment a keyword, save it, or follow. One.
- **Never fabricate.** No invented metrics, clients, revenue or outcomes
  under the user's name, even as a placeholder. If a number is needed and
  unknown, leave `{{your number}}` in the script and flag it.
- **Do not write a script around music the Page cannot use.** The safest
  route for Nebula Audio is its own music — the label owns its recordings
  (Facebook's automated system can still flag it, and disputes exist for
  that case). Meta Sound Collection is free, royalty-free and cleared for
  commercial use on Meta's apps; the Meta Commercial Music Library is the
  subset cleared for ads, boosted posts and branded content. Major-label
  music is structurally unavailable there. Commercial or non-personal use
  of music is prohibited unless licensed, and the moment a post is boosted
  or run through Ads Manager the same track is re-evaluated under
  advertising rules and is typically muted or the boost rejected. A
  sponsored post is commercial use whichever account published it. There
  is no "fair use" shortcut — 10 seconds of a popular song does not
  prevent flagging. If the idea needs the user's own voice, say so.
- **Remixes and reactions are not free originality.** Under the March 2026
  rule, a remix or overlay counts as original only when the on-screen
  creator presence presents something genuinely new. Watching along,
  reacting with facial expressions, stitching clips together, or narrating
  what's already on screen without adding anything meaningful is
  unoriginal and will be deprioritised. If the script is a reaction or a
  correction, say what is new in it — and say it in the video, not just in
  the caption.
- **No video replies to comments on Facebook.** TikTok lets a creator reply
  to a comment with a video; Facebook does not have that feature. Replies
  are text as the Page, or one private Messenger reply per comment within
  7 days. Do not write a script that promises a video reply.
- **The caption is a separate job.** Hand it to `/fb-caption`: the CLI
  Page-post text cap is **1,024 characters** — a skill must never promise
  a long Page caption through the CLI; long text must be split, shortened,
  or posted by hand. Facebook's own post limit is 63,206 characters per
  the guides, but Meta publishes no figure, so treat it as the guides'
  number, not a Meta rule. The Reels caption via the publishing API is
  2,200 characters; the in-app Reel caption limit is not published by
  Meta. The visible fold before "See more" is ~477 characters on desktop
  and ~125 on mobile by counter-site observation, not an official spec —
  the fold is the real constraint, so the first line carries the point.
  **There is no 5-hashtag cap on Facebook** — that is a TikTok composer
  rule and it does not apply here. Meta publishes no hashtag cap and no
  recommended number; the only quasi-official figure is the Facebook for
  Creators FAQ (Oct 2025) saying content with no more than 5 hashtags
  performs best. Guide consensus is 1–3 per standard post, up to 5 for
  Reels. Hashtags appear on neither Meta's Feed ranking-signal list nor
  its Reels guidance — treat them as labels that make a post easier to
  find, not as a lever for reach.
- **Links do not belong in a Reel caption.** 98.9% of US Facebook post
  views in Q2 2026 had zero external links (Meta Widely Viewed Content
  Report), and affected Pages can include links in only **2 organic posts
  or comments per month** without a Meta One subscription — links in
  comments count too, and one post with three links still uses only one of
  the two. The cap "may not apply to all Pages" (rollout in waves), so do
  not tell the user their Page is capped without checking the Page itself.
  The Page's website in its intro, its action button and its Stories are
  not posts and are reported unaffected. The free workaround most often
  recommended is comment-to-DM in Business Suite: ask people to comment a
  word and Facebook automatically sends them a DM with the link. Never put
  a link in the Reel caption by default — say where the link lives
  (intro, CTA button, or comment-to-DM) instead.

## Example

```
/fb-reel Talia Ash wrote the hard rock chorus in one take after 47 dead ones
```

```
HOOKS  (scored)
  87  STRONG  #15  The Flop Record    "My first 47 Reels averaged 300 views. Number 48 did 400,000."
                                       on screen: 47 FLOPS, THEN THIS
  86  STRONG  #3  Nobody Tells You    "Nobody tells you your first 30 Reels are supposed to flop."
                                       on screen: YOUR FIRST 30 WILL FLOP
  71  STRONG  #5  Time Collapse       "This chorus used to take me five hours. Twenty minutes now."
                                       on screen: 5 HOURS -> 20 MIN

Shooting #15: the number is yours, the turn is in the second line,
and the payoff is a chorus they can hear in the same Reel.
```
