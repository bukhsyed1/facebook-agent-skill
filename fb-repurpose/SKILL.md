---
name: fb-repurpose
description: >-
  Turn one long asset - a YouTube video, podcast, livestream, newsletter, blog
  post or client call - into a week of Facebook posts. Use when the user says
  "repurpose this", "turn this into Facebook posts", "I have a video/podcast/
  transcript", "cut this up", or pastes something long and wants it on
  Facebook.
---

# fb-repurpose

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license).*

*Facebook facts grounded in `../fb-research/FACEBOOK-RESEARCH-BRIEF.md` (researched 1 Dec 2026), §1 (originality), §2 (Reels), §3 (feed posts, links, carousels), §4 (Stories), §7 (scheduling), §15 (music) and §16–§17 (cross-posting, tool reality).*

One good long asset contains four to six posts. Most people extract one and
throw the rest away.

**Standing rule: draft for approval only. Nothing posts, publishes, comments
or messages without Syed's explicit approval each time.** This skill plans
and drafts. Syed approves each post. Only then does it go out.

## Input

A transcript, an article, a newsletter, a script, a call summary, a livestream.
If the user gives a URL and this session has a transcript tool, use it;
otherwise ask them to paste. Read the whole thing before extracting anything.

If the source is a video the user owns, ask for the file too. A Facebook post
built on their own footage beats one built on their own words read again.

## Tool reality

Facebook **has** a working CLI in this workspace, and Page publishing is one
of the things it can do — within hard limits this skill must never promise
past:

- **Page posts:** `/opt/hatch/bin/facebook-cli pages drafts create` saves a
  draft without publishing; `pages drafts publish` publishes or schedules it;
  `pages posts create` publishes or schedules directly. A Page post whose
  only media is one MP4 publishes as a Reel. Schedule window via the CLI: 10
  minutes to 29 days ahead. (Business Suite's own near end is 20 minutes —
  brief conflict #9; for hand scheduling use 20 minutes to 29 days.)
- **The CLI caps Page post text at 1,024 characters.** Facebook itself allows
  far more (guides quote 63,206 characters per post; Meta publishes no
  figure — brief conflict #12). That does not matter here: a post drafted for
  the CLI must fit in 1,024 characters, full stop. A longer caption must be
  shortened, split, or posted by hand in the app / Business Suite. Never
  promise a long Page caption through the CLI.
- **Page Stories via CLI:** text up to 1,024 characters, one PNG or JPEG
  photo, or both. **Video is NOT supported. No scheduling parameter. A
  published story cannot be edited.** Any plan that needs a video Story or a
  scheduled Story goes to the app / Business Suite, by hand.
- **What the CLI cannot do here:** no Reel cover selection, no A/B testing,
  no boosting/ads, no Group posting via API, no editing a published post
  (drafts can be edited before publishing), no pinning. Every CLI write shows
  Syed an approval card first.
- vidIQ MCP (`/opt/hatch/bin/vidiq-mcp`) can find standout videos for
  research. Everything else is manual by the user, in the app or Business
  Suite.

## Extract, do not summarise

A summary of a video is not a Facebook post. Nobody wants the summary. Go
through the asset and pull out the things that stand alone:

| pull | what it is |
| --- | --- |
| **Claims** | every sentence that would start an argument |
| **Numbers** | every figure, cost, duration, percentage |
| **Stories** | every moment with a person, a scene and a cost |
| **Mechanisms** | every "the way this actually works is..." |
| **Mistakes** | every admission of something that went wrong |
| **Lines** | every sentence already quotable as-is |

List what you found, with counts, before writing anything. If the asset yields
fewer than four items, it is thin, and four posts squeezed out of it will be
thin too. Say that.

## Then pick the format per extract

Not everything is a video. Facebook formats, grounded in the brief:

- **Claim, mistake, story** to a **Reel**. They need a voice and a face, and
  a cold open that survives the feed. Since June 2025 every video posted to
  Facebook is shared as a Reel, regardless of length or orientation, and the
  Videos tab is now the Reels tab. In the app there is no minimum or maximum
  length; Meta's own performance guidance is that shorter Reels (10–30
  seconds) drive reach while longer ones (30 seconds to 3 minutes, 3+
  minutes) drive engagement and community. **Conflict, stated not hidden:**
  via the Reels Publishing API (what schedulers use) the limit is 3–90
  seconds, at most 30 Reels per 24 hours — so the safe cross-route number
  for anything scheduled or tool-published is 3–90 seconds. (Brief §2,
  conflict #1.) Recommended export: .mp4, 1080×1920, 9:16 vertical,
  H.264, 24–60 fps. Hook in the first 2–3 seconds, payoff first, no logo
  intro, on-screen text in the first second — most viewers watch muted.
- **Mechanism, numbered list** to a **multi-photo post / carousel**. A
  swipeable set of stills people can re-read at their own pace, with the
  caption carrying the steps. An organic multi-photo post uploads 2–10
  photos in one post, arranged as a swipeable carousel-style album with one
  link for the whole post and no per-card headlines or links. **Conflict,
  stated not hidden:** guides disagree on the maximum photos in one post
  (80, 20, 10, or no cap — Meta publishes no cap, the only stated count is
  1,000 per album). Plan to 2–10 and verify in the app before promising
  more. A true per-card-link carousel (2–5 cards, up to 10 with
  `multi_share_optimized`) is built in Ads Manager as a carousel and
  published as an organic Page post. (Brief §3, conflict #14.)
- **A quotable line** to a **Story frame**, not a post. It is a throwaway by
  design. Stories last 24 hours. Video Stories run to 60 seconds at most by
  the stricter API figure (Meta's own Page Stories API page gives both 60
  and 90 seconds — brief conflict #2; plan to 60). **But the CLI cannot
  publish a video Story at all** — text up to 1,024 characters and one photo
  only, no scheduling — so a video Story is hand-posted in the app. Page
  Stories can be scheduled in Business Suite. (Brief §4; §17.)
- **A live Q&A, a debate, a real-time reaction** to **Live**. Some extracts
  only work when the audience can talk back. Live is one of the two
  exceptions to "every video is a Reel" (the other is Stories). Do not carry
  TikTok's LIVE follower threshold over here — no Facebook Live eligibility
  figure was established in the research brief, so do not state one.
  (Brief §2.)

Every Reel is 9:16 vertical. The hook is the first two seconds: in the feed
the viewer did not choose you, so the claim itself has to be the opening
line, not an introduction to it.

**Captions and the fold.** The fold ("See more") sits at roughly 477
characters on desktop and ~125 on mobile, per counter sites — device and
layout dependent, not an official figure. The fold is the real constraint,
not the character cap. Put the key information, the song and the artist, or
the question before any line break. Practical length: posts of roughly 40–80
characters consistently pull more reactions/comments than long ones (third
party, not Meta); Meta's Facebook for Creators FAQ says captions should be
short and relevant. And the CLI's 1,024-character cap (§ above) binds before
any of it. (Brief §9.)

**Hashtags are labels, not a lever.** Meta publishes no recommended number
and no claim that hashtags boost distribution; the only quasi-official figure
is the Facebook for Creators FAQ's "no more than 5 hashtags performs best".
Guide consensus is 1–3 per standard post, up to 5 for Reels. One word,
PascalCase for readability (#BrazilianPhonk), no spaces, no punctuation.
(Brief §8, conflict #21.)

## Then build the week

Each extract becomes one post and each post stands completely on its own. The
viewer has not seen the source and never will. Never write "as I said in my
latest video". The post is the thing.

Assign a hook formula from `fb-reel/hooks.json` to each and vary them. Five
posts from one source with the same hook shape reads as a content mill,
because it is one. (Note: `fb-reel` is the Facebook reel skill in this same
pack; if its `hooks.json` is not yet in place, say so rather than inventing
formula numbers.)

If the source is the user's own video, **use the actual footage**. The clip
where they said the thing, with the real reaction in it, beats a re-record
every time. Cut on the sentence, not on the breath.

Order across the week so the strongest claim goes first, the story lands
midweek, and the mechanism goes last, when the people who liked the earlier
ones are watching for it.

## The originality rule — the March 2026 gate on all of this

Meta's Newsroom post "Rewarding Original Creators on Facebook" (12 Mar 2026)
says Meta is "committed to prioritizing original content in Facebook Feed and
Reels, while reducing the reach of unoriginal content." Content filmed or
produced directly by a creator or owner of a Page counts as original. Simply
watching along, reacting with facial expressions, stitching clips together,
or narrating what is already on screen — without adding anything meaningful —
counts as unoriginal and will likely be deprioritised. Duplicative content
or minor edits to someone else's post (re-uploading posts the Page had no role
in creating; adding borders, captions, changing speed) counts as unoriginal.
Pages that keep posting primarily unoriginal content "may see their account
deemed non-recommendable and demonetized." (Brief §1.)

What that means for repurposing: **repurposing Syed's own work is original;
repurposing anyone else's is not.** Every extract in the week must come from
an asset Nebula Audio owns or made, with something genuinely new added — a
fresh angle, new information, a substantial improvement — not a trim, a
border or a caption slapped on someone else's clip. If the source is not
Syed's, say so and stop.

## Cross-platform repurposing

### Instagram Reels → Facebook

- **Use the original file, never the version with the Instagram watermark.**
  A watermarked re-upload reads as a repost — and under the March 2026
  originality rule above, re-uploaded or barely-edited content is
  deprioritised. Pull the clean export from the camera roll or the editing
  project.
- **Re-check the sound before posting — the licence differs by account and
  by purpose.** Meta licensed popular music for personal, non-commercial
  posts. The moment a post is boosted, run through Ads Manager, or paid for
  by a brand, the same track is re-evaluated under advertising rules and is
  typically muted or the boost rejected. Any use that promotes a business
  counts as commercial, whichever account published it. For Nebula Audio the
  safest route is the label's own music (original audio recorded as part of
  the video, or a finished video with its own track imported) — though
  Facebook's automated system can still flag it, since it cannot always
  confirm ownership. Other safe sources: Meta Sound Collection (royalty-free,
  cleared for commercial use on Meta's apps) and the Meta Commercial Music
  Library (the subset cleared for ads, boosted posts and branded content).
  A track that was fine on Instagram can be muted on Facebook. Check it
  before the post goes live, not after. (Brief §15.)
- **If a sound is removed, Facebook mutes the Reel** (muted Reels show a red
  audio icon on the Page). The app then lets you replace the music, or you
  can download the Reel from Business Suite and republish with new audio.
  Dispute it through the notification if you believe you have the rights.
  Using 10 seconds of a popular song, or claiming fair use, does not prevent
  flagging. (Brief §15.)
- **Re-cut the hook for the Feed cold open.** An Instagram audience that
  follows you gives you a beat. A Facebook feed viewer gives you none. Open
  on the claim, the number, or the reaction, in the first two seconds.

### Facebook → Instagram

- **Use the original file, never the version with a Facebook watermark or
  download stamp.** The watermark is the same repost signal in the other
  direction.
- **Re-check the sound licence the same way.** A sound licensed for Facebook
  is not automatically licensed for Instagram, and a track that was fine on
  Facebook may not exist on Instagram at all. The Meta Commercial Music
  Library licence covers Meta surfaces only.
- **Cross-posting is three separate mechanisms, not one.** Accounts Center
  sharing (between your own Facebook Page and Instagram account; Reels and
  Stories flow, regular feed posts do not), Meta Business Suite cross-posting
  (create once, publish to Page and Instagram together), and Instagram
  professional account → Facebook Page crossposting. Enabling one does not
  enable the others. Text-only posts do not cross-post to Instagram
  (Instagram needs a photo or video — turn the text into an image/carousel
  first); link posts lose the link (links in Instagram captions are not
  clickable). The same asset is scored by two different ranking systems —
  share the asset, adapt the words. (Brief §16.)
- **Re-cut the caption.** A caption written for Facebook usually needs its
  link or call to action reworked for the platform it lands on. Facebook
  Reels captions run to 2,200 characters via the API (in-app limit not
  published by Meta); the CLI caps Page post text at 1,024 characters, so a
  cross-posted caption drafted here must fit that first.

### Links — the 2-link cap applies to repurposed posts too

Links in the post body **and** links in comments count toward Meta's 2-link
monthly cap for affected Pages (free allowance resets on the 1st of each
month; the cap "may not apply to all Pages"). 97.3% of the most-viewed US
posts in Q1 2025 contained no external link; in Q2 2026, 98.9% of US Facebook
post views had zero external links. **Do not put a link in a repurposed post
except when Syed has explicitly said this post is one of the month's two,
and the Page's cap status has been checked.** The native workaround is a
comment trigger in Business Suite (ask people to comment a word, Facebook
sends them a DM with the link) — set up by hand, per Page. The "link in
first comment" workaround is dead for capped Pages, because comments count.
(Brief §3, conflicts #4–#5.)

## Output

```
SOURCE: "Why we killed discovery calls" (42 min podcast, 8,900 words)

FOUND  5 claims, 9 numbers, 3 stories, 4 mechanisms, 2 mistakes, 7 quotable lines

WEEK
TUE  REEL      #2  Negative Command  Stop running discovery calls
                                     use the 14:20 clip, he laughs at the end
WED  CAROUSEL  Job B caption         The 4-question form that replaced the call
FRI  REEL      #21 Mid-Sentence      "...and he asked for a refund nine days later"
SUN  STORY     quotable line         "...six hours a week back, one deleted link"
                                     (hand-posted in the app — CLI cannot do video Stories)

Say "write Tuesday" and I will draft it.
```

Then draft on request, one at a time, each through `/fb-reel` and
`/fb-humanizer`, and read `~/.claude/facebook/voice.md` if it exists. There
is no brand-voice file yet — Syed wants the voice natural and human, not
computerized, and the draft of that file is still open. Until it exists,
write plain and human and do not invent a voice file. Do not dump four
finished scripts at once. They will all sound the same and the user will
shoot none of them.

Record each post's hook formula in `~/.claude/facebook/log.md` so `/fb-plan`
can read it back later. Keep every drafted Page post under the CLI's 1,024
character cap, or flag it as hand-post only.

## Sources

Facts above are grounded in the Facebook Research Brief
(`~/workspace/custom-skills/fb-research/FACEBOOK-RESEARCH-BRIEF.md`,
researched 1 Dec 2026), §1 (March 2026 originality update), §2 (Reels:
all-videos-are-Reels, lengths, hooks), §3 (feed posts, link posts, the
2-link cap, carousels), §4 (Stories), §7 (scheduling window), §8 (hashtags),
§9 (captions and the fold), §15 (music / copyright) and §16–§17
(cross-posting, tool reality), and in the facebook-cli connector doc
(`/opt/hatch/connectors/facebook_cli/CONNECTOR.md` and
`references/pages-publishing.md`, `references/pages-stories.md`). Key sources:
Meta Newsroom, "Rewarding Original Creators on Facebook", 12 Mar 2026; Meta
for Creators, all-videos-are-Reels announcement, 17 Jun 2025; Meta Help
Center, "About links in organic Facebook Page posts and comments"; Meta
Business Help Center, Requirements for Facebook Reels; Meta, Music
Guidelines; SCB Agency, "Meta enables cross-platform publishing", Nov 2026.
