---
name: fb-caption
description: >-
  Write the Facebook caption - the line that survives the "See more" cut
  (about 125 characters on mobile, about 477 on desktop, both observed),
  the body, the single ask, the search terms and one to three hashtags (no
  hard cap on Facebook) - and lint it before it goes out. Use when the user
  says "write the caption", "caption this", "what do I put in the
  description", has a Reel, a photo or a multi-photo post ready and needs
  the text, or asks about hashtags.
---

# fb-caption

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026).
Where the brief lists a conflict or an unverified claim, this skill says so
rather than picking a side silently.*

One tool lives in this folder and it runs:

```bash
python3 caption.py caption.txt
python3 caption.py caption.txt --keywords "dark fantasy,talia ash hard rock"
```

It prints the caption the way Facebook prints it: roughly the first 125
characters in a box (the observed mobile fold, or the first line break,
whichever comes first), everything else behind "See more". Read that box
before you read anything else you wrote.

**Draft for approval only. Nothing in this skill posts, publishes, or
messages anything.** The caption is a draft; Syed approves it, and only then
does it go out — via the CLI where it can, or pasted by hand where it cannot.

## Tool reality

Facebook **has** a working CLI in this workspace, unlike TikTok — and that is
exactly why the caption limit matters here.

What the CLI (`/opt/hatch/bin/facebook-cli`, JSON out) can do for captions
(connector doc + brief §17):

- `pages drafts create --page-id <id> --text '<exact text, up to 1,024
  characters>' [--file ...]` — save a Page post as a draft without publishing
  it, so Syed or another Page admin can review it first. This is the natural
  route for an approved caption.
- `pages drafts publish --page-id <id> --draft-id <id> --privacy PUBLIC
  [--scheduled-publish-time <Unix seconds, 10 minutes to 29 days ahead>]` —
  publish or schedule the saved draft as it is. The approval card shows the
  draft's full text and media.
- `pages posts create` — publish or schedule directly, without a draft, when
  Syed already has the final text and media. Same 1,024-character text cap;
  up to 80 files per post; a Page post whose only media is one MP4 publishes
  as a Reel.
- `pages drafts edit` — change a draft's text before publishing. Published
  posts cannot be edited via the CLI.
- `pages stories create` — Story text up to 1,024 characters, photo-only.

What it cannot do: edit a published post or comment; delete a post; pin a
post or a comment; schedule a Story; post a Story video. Anything else is
manual by the user in Meta Business Suite / the app. **Every CLI write shows
Syed an approval card first. This skill drafts for approval only and never
executes a write.** When a caption is approved, name the exact command —
never run it without approval.

## The limits, grounded

Two numbers, for two routes — do not quote one as "the" caption limit:

- **Via the CLI (Page posts): 1,024 characters.** This is the CLI's cap, and
  the one the linter enforces. A caption longer than 1,024 characters cannot
  go out through `pages posts create` or `pages drafts create`. Long text must
  be split, shortened, or posted by hand.
- **In-app: unverified.** The 63,206-character figure printed in every 2026
  guide traces to a TechRadar report of 1 Dec 2011 quoting the Facebook
  engineer who set it; Meta's own Help Center and Graph API Page Feed
  reference state no maximum for a post's `message` field (brief §9,
  conflict 12). Treat 63,206 as the guides' number, not a Meta rule. The
  linter does not enforce it.

**The visible fold is ~125 characters on mobile and ~477 on desktop, or the
first line break, whichever comes first.** Those are observed figures from
counter sites (Postify, SocialKit, Kadenzo, 2026), device / language /
layout dependent; a line break can fold it earlier. Meta publishes no fold
number, so say so whenever it comes up. The linter defaults to the mobile
fold (125) because most of the audience reads on a phone. A caption
engineered to end exactly at the cut will fold early on someone else's phone.

**Hashtags and mentions count toward the character total. Emojis count as
characters.** (ContentStudio bio/counter pages, 2026.)

**Reels caption via the publishing API: 2,200 characters.** Via the API, not
the app; the in-app Reel caption limit is not published by Meta (brief §9).
The CLI's 1,024 is stricter, so 1,024 is the number that governs anything
posted through the CLI.

## The 2-link Meta One cap — the highest-stakes rule in this skill

Meta's Help Center article "About links in organic Facebook Page posts and
comments" states that affected Pages can "include links in up to **2 organic
posts or comments per month**" without a subscription (brief §3). The free
allowance resets on the 1st of each month. Meta One tiers: Essential
$14.99/mo = still 2; Advanced $49.99 = 8; Expert $149.99 = 20; Max $499.99 =
unlimited. **Links in comments count toward the 2, exactly like links in the
post body.** One post with three links still uses only one of the two.
Exemptions Meta lists: extra links in the comments of a post that already has
a link; links to Meta's own apps; links from Facebook's affiliate
partnerships; links in ads. The Page's website in its intro, its action
button and its Stories are not posts and are reported unaffected.

Two things follow, and the linter enforces both:

1. **A caption must never promise a link.** No "link in bio", no "link in the
   first comment", no "link below" — unless that month's link budget has been
   checked and the link is actually going in that post. A caption that promises
   a link the Page cannot post is a broken promise to the audience and, for a
   capped Page, a wasted slot. The linter FAILs any link, and any
   link-promise phrase, in the caption.
2. **The "link in first comment" workaround is conflicted — do not teach it
   as reliable.** Pre-cap guides (and the TikTok-era playbook) say post
   natively and put the link in the first comment. Meta's current Help Center
   article counts links in comments toward the 2-per-month cap, so the
   workaround is dead for capped Pages and alive only for Pages the cap has
   not reached — and Meta says the cap "may not apply to all Pages" (brief
   conflicts 4 and 5). State the conflict; do not present the workaround as a
   trick that works.

Also: the cap is a rollout, not a universal fact. **Do not tell Syed his Page
is capped (or not) without checking the Page itself.** And even uncapped,
link posts are reach-poor: 98.9% of US Facebook post views in Q2 2026 had
zero external links (Meta Widely Viewed Content Report). The "70–80% less
reach" figure for link posts circulates widely but no primary Meta document
stating it was found — do not state it as a Meta fact (brief conflict 3).

## First, decide which job this caption has

This is the decision that ruins captions when it is skipped.

**Job A: the video already hooked them.** A Reel carries its own hook in the
first two to three seconds, spoken and on screen. The caption is not a second
hook and competing with the video is how you lose both. Its job is the ask,
the context that makes the ask make sense, and the words people search.

**Job B: the caption is the content.** A photo, a single image, a multi-photo
cover that opens a loop. Here line one is the hook and it works exactly like
a video hook: concrete, short, and cut off at a cliff rather than mid-clause.

Ask which one you are writing. If the user has a Reel with a strong hook,
write A and say why.

## The shape

```
Line 1      ~125 characters of visible space on mobile (~477 desktop,
            both observed, not official).
            Job A: the ask, plainly.
            Job B: the hook.
            Never a greeting, never a hashtag, never an emoji as the first
            character.
Body        short paragraphs, one line of white space between each. Two to six
            of them. This is where the search terms live.
The ask     one. Comment a keyword, save it, or share it. One.
Hashtags    one to three, on their own line at the bottom, or none.
```

Almost nothing needs 1,024 characters. A caption that earns the tap and then
delivers 400 characters beats one that delivers 1,000. Practical length
(third-party, not Meta): posts of roughly 40–80 characters consistently pull
more reactions/comments than long ones; Meta's Facebook for Creators FAQ says
captions should be short and relevant to the post's topic (brief §9).

On Feed the caption sits above or below the media, competing with the action
row and, on mobile, with very little room. The first line has to earn its
space — and on Facebook the first line is also what the "See more" cut hides.

## Hashtags, honestly — and the correction vs TikTok

**There is NO 5-hashtag cap on Facebook.** TikTok's composer enforces a hard
cap of 5 hashtags per post since Aug 2025; Facebook publishes no hard cap, no
recommended number, and no claim that hashtags boost distribution. Hashtags
appear on neither Meta's Feed ranking-signal list nor its Reels guidance
(brief §8). Do not carry the TikTok cap over — the linter WARNS above 5, it
does not FAIL.

What Meta does say, officially (Help Center, "Using hashtags"): a hashtag
must be written as a single word, without any spaces; you can include numbers,
but punctuation and special characters (like $ and %) won't work. Hashtags
turn topics into clickable links and help people find posts about topics
they're interested in. A hashtag never widens a post's audience beyond its
privacy setting.

The figures that do exist are all guides, and they conflict (brief
conflict 21):

- 1–3 hashtags per standard post (guide consensus).
- 2–5 per post (Sprout Social).
- Up to 5 for Reels; Meta's Facebook for Creators FAQ (Oct 2025) says content
  with no more than 5 hashtags performs best, and irrelevant hashtags can make
  reach suffer in the long run.

So: one to three, specific, as topic labels, on their own line at the bottom.
That count is a practical default from third-party guides, not a Facebook
rule. Long hashtag blocks read as spam / cross-posted filler and send mixed
signals. Mix niche + high-volume; prioritise relevance — Meta warns loosely
related hashtags may temporarily raise impressions but reduce engagement
quality and hurt long-term algorithmic standing. Where hashtags still do real
work: Groups with an established tag convention, campaign tags run across
several platforms, and local/event tags. For a Page post, shares, Groups and
paid distribution are what reach strangers — not tags.

`#fyp`, `#foryou`, `#foryoupage`, `#viral`, `#trending` describe nothing on
Facebook either. Cut them.

Formatting: one word, PascalCase for readability (#BrazilianPhonk), no spaces,
no punctuation, numbers allowed.

## Search terms matter more than hashtags now

Facebook search reads the caption text. So the phrase the user wants to be
found for goes in the caption as a phrase a human would type, in a sentence
that reads normally. "Dark fantasy" as words in line three, not
"#darkfantasy" in a block at the bottom.

Ask for two or three of those terms, then pass them to the linter:

```bash
python3 caption.py draft.txt --keywords "dark fantasy,talia ash hard rock"
```

## Rules

- **No link in the caption, and no promise of one.** See the Meta One cap
  above. The linter FAILs links and link-promise phrases. If there is a link
  to share, it goes in the post itself — spending one of the month's 2 slots,
  checked first — or in a Business Suite comment-to-DM automation (see
  `/fb-story`), never as a promise the caption cannot keep. Say so in the
  receipt.
- **One ask.** Two asks is the same as none. `caption.py` counts them.
- **The keyword ask needs a keyword people can type.** One word, no spaces, no
  emoji, and say it out loud in the video too. `Comment LITURGY` works.
  `Comment "the new album"` does not.
- **Emoji as punctuation, not decoration.** The linter flags anything over
  4 per 100 characters.
- **Alt text is worth 20 seconds.** For photo posts, write it. It is read by
  screen readers. The CLI accepts per-file media captions
  (`--media-caption '<1-based file index>=<caption>'`).
- **The sound is part of the caption's job, but it is not a reach lever.**
  For a Page, the safe sounds are the label's own recordings and Meta Sound
  Collection tracks. Never write a caption that assumes a chart song the Page
  does not own or license — a boosted post re-evaluates the same track under
  advertising rules and is typically muted or rejected.
- **No engagement bait, no clickbait, no "share to enter".** Engagement bait
  and clickbait get reduced distribution in Feed under Meta's Content
  Distribution Guidelines, and a Page giveaway cannot make people share the
  post, tag friends or post on a personal profile to enter — entering by
  liking or commenting is the allowed route (brief §1, §3).
- **Originality, in the caption too.** The March 2026 originality update
  deprioritises duplicative or low-value-edited re-uploads. A caption copied
  word-for-word from someone else's post is part of the same problem. Write
  the Page's own words.

## The loop

1. Decide Job A or Job B and say which.
2. Draft it.
3. Run `/fb-humanizer` on it. Captions are short, so slop is louder here than
   anywhere else in the pack. (Voice note: no `voice.md` exists yet for the
   Nebula Audio Pages — Syed wants the voice natural/human, not computerised;
   the draft is still open. Do not invent a voice file.)
4. Run `caption.py` with the user's search terms. Fix every FAIL. Decide on
   every WARN out loud rather than silently.
5. Print the copy-ready block, then the receipt:

```
CAPTION READY
job:        A - the video carries the hook
visible:    112 of ~125 characters used before the cut (observed mobile fold, not official)
ask:        one, comment LITURGY
hashtags:   2
links:      0 (month budget: 0 of 2 used — checked)
search:     "dark fantasy" in line 3, "talia ash hard rock" in line 5
linter:     READY
```

Nothing is posted. The user pastes it — or, once approved, it goes out via
`pages drafts create` / `pages posts create` with the exact text, after the
approval card.

## Facebook corrections vs the TikTok pack

- **No 5-hashtag cap.** TikTok FAILs a sixth tag; Facebook WARNS above 5.
- **Caption limit is 1,024 via the CLI**, not 2,200 (TikTok API). The in-app
  figure (63,206) is unverified — guides only, no Meta source.
- **Fold is ~125 mobile / ~477 desktop**, not TikTok's ~80–100.
- **Links are a monthly budget, not dead text.** On TikTok a URL in a caption
  is simply unclickable. On Facebook it spends one of 2 monthly link slots
  (for affected Pages) — and a link *promise* is a FAIL even when no URL is
  present.
- **Pinned comments work on Facebook** (one per post, Page-admin only) — a
  caption can point at the pinned comment for the ask, where the CLI cannot
  pin it itself. See `/fb-comment`.
