---
name: fb-story
description: >-
  Write the day's Facebook Stories - the frame-by-frame sequence, which
  stickers to use where, and the one that moves people into the DMs. Use when
  the user says "stories", "what do I post on my story", "story sequence",
  "poll idea", "I have nothing to story about", or wants to sell something
  without making a post about it.
---

# fb-story

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026).
Where the brief lists a conflict or an unverified claim, this skill says so
rather than picking a side silently.*

Stories are not a smaller feed. The feed is how strangers find you. Stories are
how the people who already follow the Page decide whether you are a person
worth buying from, and they are the only surface on Facebook where a tap turns
into a conversation in one move.

Nobody outside your followers sees these, so the job is completely different:
depth, not reach.

**Draft for approval only. Nothing in this skill posts, publishes, or messages
anything.** The frames are drafts; Syed approves them, and only then does
anything go out — via the CLI where it can (photo only), or by hand in the
app / Meta Business Suite where it cannot.

## Tool reality

Facebook **has** a working CLI in this workspace, unlike TikTok — but for
Stories it is narrower than it looks.

What the CLI (`/opt/hatch/bin/facebook-cli`, JSON out) can do for Page
Stories (connector doc, `pages-stories.md` + brief §17):

- `pages stories list --page-id <id>` — the Page's live Stories from the last
  24 hours, with view counts / metrics. An empty list means nothing is live,
  not that the Page never posts Stories.
- `pages stories get --page-id <id> --story-id <id>` — read up to 10 specific
  Stories with their metrics (views, unique viewers, engagements, reactions,
  shares, clicks, rates).
- `pages stories create --page-id <id> [--text '<up to 1,024 characters>']
  [--file '<PNG or JPEG photo>']` — publish a Story as the Page with text, one
  photo, or both. **Video is NOT supported. There is no scheduling parameter.
  A published Story cannot be edited.**

What it cannot do — route to the app / Meta Business Suite instead:

- **No Story video via the CLI, and no Story scheduling via the CLI.** A video
  Story, or a scheduled Story, is manual in the app or Business Suite.
  (Business Suite *can* schedule Stories for a Page — desktop and app. A
  personal-profile Story cannot be scheduled. Brief §4.)
- **No Messenger / DM commands at all.** The CLI cannot read or send DMs, set
  auto-replies, or do comment-to-DM. Any DM funnel in this skill is manual in
  the app / Business Suite — see "The DM funnel, done honestly" below.
- No editing of a published Story (Facebook does not allow it, and no command
  changes one). No Story cover selection, no A/B testing, no boosting/ads.

**Every CLI write shows Syed an approval card first. This skill drafts for
approval only and never executes a write.** When a Story is approved, name the
exact command — never run it without approval.

## What Facebook Stories are, grounded

- **Stories are photos or videos visible for 24 hours, then they disappear
  from public view.** *(Facebook Help Center, via SocialRails, "How to Use
  Facebook Stories: Complete 2026 Guide", 2026; brief §4.)*
- **Specs: 9:16, 1080×1920 recommended; 24–60 fps; Story photo up to 10 MB**
  (JPEG, PNG, GIF, BMP, TIFF via API). Photo display time is about 5 seconds
  per photo by default (brief §4).
- **Video length: conflicted — 60 seconds vs 90 seconds (brief conflict 2).**
  Meta's own Page Stories API page gives both numbers: 90 seconds in its spec
  table ("video Story 3–90 seconds"), 60 seconds in its limitations list ("a
  video story can not exceed 60 seconds"). Guides apply 60 seconds as the
  stricter figure. The in-app record limit is not published by Meta at all.
  Longer uploads are trimmed or split rather than rejected, which is why users
  report inconsistent limits. **Plan video Stories at 60 seconds or under, and
  verify in the app.** Do not state one number as fact. And via the CLI there
  is no video at all — photo only.
- **Story insights:** Page Story metrics stay viewable in Insights for 28
  days. A personal-profile Story shows only a viewer list, visible only to the
  owner, and it is gone with the Story (brief §4).
- **Stories do NOT support captions, hashtags or music credits the way regular
  posts do**, per some guides; link stickers as on Instagram are not
  documented for Facebook Stories — the documented link-style control is the
  desktop Page photo-Story "Add button", pointing at the Page's Facebook shop
  or a linked page (brief §4, conflict 8). Do not build a Story around a link
  sticker. Whether link stickers exist in the mobile Story editor in late 2026
  was not established — say so if it comes up.

## Highlights / Featured — the save route, with a caveat

**Highlights DO exist on Facebook — for profiles.** Facebook's Help Center
documents Story Highlights: go to your profile, tap New (or Story highlight),
pick the stories, name the highlight, choose a cover and save it. Highlights
keep Stories on the profile after the usual 24 hours, until removed. They are
built from the Story archive; the people allowed to see the Story can also see
the Highlight. (Meta's article carries a stray line telling the reader to log
in to the Instagram app — guides flag this as an error in Meta's own page;
the steps underneath are for the Facebook app. Brief §4.)

**For Pages, Highlights are undocumented — say so, do not assume them.**
One guide states "Pages can create and manage Highlights in Meta Business
Suite"; no Meta page confirming Page Highlights was found in this window
(brief conflict 7). What is confirmed for Pages:

- A **Story archive** toggle exists (Page → three-dot menu below the cover
  photo → Story Archive → gear icon). When the archive is on, Page Stories are
  saved to the archive after 24 hours. With the archive switched on,
  photos/videos are archived automatically once they disappear; only the owner
  can see the archive. A Story deleted manually before it expires is NOT saved
  to the archive.
- The row near the top of a profile is what Meta calls the **Featured**
  section; story Highlights live inside it as Featured collections. Pages pin
  posts with "Pin to Featured", placing them in a Featured section above the
  timeline. (Do not confuse this with a Story Highlight.)

**Use it in the daily shape:** anything worth keeping past 24 hours — the
offer, the proof, the FAQ answers — gets archived the same day (archive on,
always), and swept into a named Highlight **only once Page Highlights are
verified in the app**. Until then, the archive is the save route. A Story that
never reaches the archive is a nudge; a Story saved is a permanent asset.

Do not write "Facebook has no Highlights" anywhere — that premise is wrong for
profiles. And do not write "save it to the Page Highlight" as if Page
Highlights were confirmed — that premise is unverified.

## The daily shape

Three to seven frames a day. Beyond about seven, the tap-forward rate climbs
and the last frames play to nobody, which is exactly where people put the ask.

```
1       THE OPEN     something happening today, with a face or a hand in it.
2-3     THE MIDDLE   the actual content: the process, the result, the mistake.
4       THE ASK      one sticker. Poll, question sticker, or emoji slider.
5       THE CLOSE    the answer, the outcome, or tomorrow's setup.
```

Put the ask at frame 4, not frame 7. Completion drops with every tap and the
ask should be seen by the people who are still there.

**CLI constraint on the shape:** frames that go out via the CLI must be photo
or text — one PNG/JPEG photo, text up to 1,024 characters, or both. A video
frame cannot go out via the CLI. When the day's shape needs a video frame,
say so in the plan and mark it "app only".

## The stickers, and what each is actually for

Only stickers Facebook Page Stories actually has, per Meta's Help Center
article for Page Stories: **music, polls, location, feelings and GIFs**.
Stickers cannot be added to text Stories. (Brief §4.) There is no documented
link sticker, countdown, quiz, or "add yours" in Facebook Stories — do not
write one into a sequence.

| sticker | job | use when |
| --- | --- | --- |
| **Poll** | the cheapest tap there is | you want volume of response, not information |
| **Question sticker** | harvesting the exact words people use | you need content ideas or objections, verbatim |
| **Music** | the mood under a photo Story | the frame is a still and needs movement it does not have. Needs the Facebook app for iOS/Android; not available to everyone yet; cannot be added to text Stories; if Meta later loses the rights to a song used, the Story may be muted or blocked. |
| **Location** | place the moment | the frame is tied to a place worth naming |
| **Feelings** | a one-word emotional label | the frame is a mood, not information |
| **GIFs** | a reaction, not a message | the frame needs a beat of humour |
| **Text** | the caption the Story does not have | one short line per frame, never a paragraph |

The question sticker is the most undervalued one in the list. Every answer is
a caption, a Reel hook, or a DM opener written in the audience's own words.
Feed them to `/fb-reel` as hooks.

**Music warning for Stories:** the licensed-music audio library works in
Stories on the mobile app only. For a Page, the safe sounds are the label's
own recordings and Meta Sound Collection tracks edited in beforehand. Never
plan a Story around a chart song the Page does not own or license — if Meta
later loses the rights to a song used, the Story may be muted or blocked for
other viewers (brief §4, §15).

## Rules

- **A face or a hand in the first frame.** Text on a coloured background gets
  tapped through, and the first frame decides whether the rest get watched.
- **One idea per frame.** Reading a paragraph on a story is not a thing anyone
  does.
- **Keep text in the middle.** On 1080x1920, clear of the top profile row and
  the bottom reply bar. Facebook publishes no safe-zone pixel spec — the rule
  is the middle band, not a number.
- **Talk to one person.** "You" singular. Stories are the closest thing to a
  DM that is not one.
- **Do not repost your own feed post to stories with no comment.** It is the
  single most ignored frame on the platform. If you are pointing at a post, say
  what happened in the comments and why it is worth going back for.
- **Sell on stories, not in posts.** Three frames of context, one frame of
  offer, one frame of proof. That sequence sells more than a feed post about
  the same thing and costs you no reach.
- **Archive the keepers the same day.** Offer, proof, and FAQ answers go to
  the Story archive before the 24 hours run out (archive on, always), and to a
  named Highlight only once Page Highlights are verified in the app — or they
  are gone.
- **Originality, in Stories too.** The March 2026 originality update covers
  Feed and Reels; a Story that is a re-upload of someone else's clip is still
  someone else's clip. Build the Page's own frames.

## The DM funnel, done honestly

The sequence that works: a story that names a problem, a question sticker or
a poll that lets people say "that's me", and then a reply to each person who
answered. The conversation starts because they spoke first.

**There are NO Messenger / DM commands in the CLI.** The connector cannot read
or send DMs, set auto-replies, or do comment-to-DM (brief §11, §17). Every
reply in this funnel is manual, in the app or in Meta Business Suite Inbox.
Say so in the plan; never write a step that implies the agent sends the DM.

What is real, in Business Suite, and what the funnel can use:

- **Native auto-replies** live in Business Suite → Inbox → Automations:
  Instant reply / Auto reply, Away message, Frequently asked questions,
  Contact information / Location / Hours, Custom keywords (desktop only, up
  to 5 keywords per automation, case-sensitive, sent after 15 minutes unless
  answered first), and **Comment to message** (send a DM to someone who
  comments with a specific keyword). Native auto-replies cap at roughly 500
  characters. Availability varies by region/Page (brief §11).
- **Comment-to-DM is the free workaround most often recommended for the
  2-link cap** (brief §11): ask people to comment a word and Facebook
  automatically sends them a DM with the link. It is a Business Suite
  automation, not a CLI step, and it must be set up in Business Suite before
  the Story goes out — do not promise it in a Story until it is.
- **The 24-hour messaging window** (official Messenger Platform policy): a
  Page may send any message, including promotional content, within 24 hours of
  the person's last action. Outside it, message tags cover non-promotional
  updates, and the Human Agent tag covers manual replies for up to 7 days.
  After a Click-to-Messenger ad, the window extends to 7 days.
- **Private Replies** (official): a Page may send exactly one Messenger
  message to a person who commented on a Page post, within 7 days of the
  comment. The 24-hour window opens only if the person writes back.
- **What opens a conversation** (official): the person sends a message to the
  Page, clicks a call-to-action button, clicks a Click-to-Messenger ad, uses a
  Messenger plugin, clicks an m.me link, or reacts to a message. **A Page
  cannot cold-message someone who has never interacted.**

The rule is simple: **they act first, then you reply.** Bulk DMing people who
did not interact is not a feature and it is what gets accounts restricted.

## Output

The frames in order, each with what is on screen, what is said, and which
sticker, plus what to do with the answers — and which frames get archived /
Highlighted:

```
STORIES  ·  Tuesday  ·  5 frames

1  [selfie, walking]      "Third mix note this year. Same reason."
2  [screen recording]     the lyric, highlighted
3  [talking]              "Approval is a feeling. Delivery is a date."
4  [poll]                 "Have you been burned by a late approval?"  Yes / Not yet
5  [text on photo]        "Reply and I will send you the clause."

After: everyone who votes Yes gets a reply in Business Suite Inbox. That is
the whole funnel. (Manual — no DM commands in the CLI.)
Archive: frame 5 (the offer) → Story archive, same day. Highlight only once
Page Highlights are verified in the app.
```

Nothing is posted. The user posts it — photo frames via the CLI only after
approval, video frames and scheduled frames in the app / Business Suite.

## Facebook corrections vs the TikTok pack

- **Story video length is 60s vs 90s on Meta's own API page** — plan 60s or
  under, verify in the app. TikTok's dispute was 15s vs 60s; the numbers are
  different, the honesty is the same.
- **Page Stories via the CLI are photo-only, no video, no scheduling.**
  TikTok had no CLI at all, so there was nothing to get wrong; on Facebook
  the CLI exists and its Story limits must be stated.
- **Stickers are music / polls / location / feelings / GIFs** (Help Center for
  Page Stories), and none on text Stories. TikTok's list was different — do
  not carry it over.
- **Highlights are documented for profiles, unverified for Pages.** TikTok
  Highlights are documented; Facebook Page Highlights are not. Say so.
- **The DM funnel is manual.** TikTok Story comments already arrive privately
  via DM. On Facebook there are no Messenger/DM commands in the CLI at all —
  replies are manual in Business Suite Inbox, and comment-to-DM is a Business
  Suite automation, not a CLI step.
