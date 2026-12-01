---
name: fb-viral
description: >-
  Go and find the Facebook Reels that are actually working right now in the
  user's niche, rank them by how far each beat its own Page, name the hook
  formula each one used, and turn that into a swipe file they can shoot from.
  Use when the user says "find viral videos", "what's working right now",
  "what are people posting in my niche", "reverse engineer this Page", "build
  me a swipe file", "why is this Reel doing numbers", or asks what to make
  next and has no evidence to answer with.
---

# fb-viral

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026). Where
the brief lists a conflict or an unverified claim, this skill says so rather
than picking a side silently.*

The research skill. Everything else in this pack writes; this one goes and
looks. Run it monthly, not daily. Formulas last a season.

One tool lives in this folder and it runs:

```bash
python3 swipe.py captured.tsv --out ~/.claude/facebook/swipe.md
```

## Tool reality

Facebook **does** have a working CLI in this workspace, unlike TikTok
(`/opt/hatch/bin/facebook-cli` — see
`/opt/hatch/connectors/facebook_cli/CONNECTOR.md` and the
`pages-inspiration.md`, `pages-insights.md` and `pages-stories.md`
references). What it can do for this skill:

- `pages inspiration best-time --page-id '<page_id>'` — when the Page
  should post, from when its audience is most active or when its past
  posts got more views. Returns `recommended_time`, `timezone`,
  `effective_window` and `source`; run it once per Page per request.
- `pages inspiration content-ideas --page-id '<page_id>'` — post ideas
  drawn from recent posts by similar creators (limit 1–10, default 5).
- `pages inspiration trending-topics --page-id '<page_id>'` — topics
  trending on Facebook, ranked for the Page's niche when Facebook has a
  niche for it.
- `pages inspiration trending-audio --page-id '<page_id>'` — audio tracks
  trending on Facebook. Name tracks and artists exactly as returned.
- `pages inspiration niche --page-id '<page_id>' --recommendation-type
  <top_content or top_creators>` — top posts or top creators in the Page's
  niche, as examples to learn from.
- `pages posts list` / `pages posts get` — the Page's **own** published
  posts with full lifetime metrics (views, unique_viewers, engagements,
  clicks, saves, video watch time, completion, retention graphs, views by
  country / paid-organic / follower status / traffic source). This is
  where real outlier multiples come from.
- `post read --post-id '<post_id>'` / `post comments read` — read a
  specific post and its comments, including a post found through
  inspiration. `saved list` reads the user's own Saved items.

What it cannot do, and the honest limit this skill works inside: **do not
claim vidIQ — it is TikTok/Instagram only.** There is no vidIQ equivalent
for Facebook in this workspace, no hashtag search/analytics beyond
`top_hashtag_count` in account insights, no Messenger/DM commands, and no
scraping. And one hard limit on the inspiration data: `pages inspiration
niche --recommendation-type top_content` returns **only post IDs, with no
post text, creators, counts or links** — report how many posts Facebook
recommended and give their IDs; do not describe the posts or name creators,
follower counts or links from that output alone. A recommended post can
then be read with `post read --post-id`, but view counts for other Pages'
posts are not exposed through the CLI, so a competitor's outlier multiple
often cannot be computed from CLI data at all. Say so when it is true:
rank competitor rows by hook formula and structure, and reserve true
multiples for the Page's own posts, where `pages posts list/get` gives
both the views and the baseline. Anything else is manual reading by the
user in the app or browser. **This skill drafts for approval only and never
posts, follows, likes or messages anything.**

## The one idea that makes this worth doing

**Raw views are not evidence.** A Page with two million followers doing
400,000 views had a quiet Tuesday. A Page with four thousand followers
doing 400,000 views found something, and that something is copyable.

So everything here ranks on the **outlier multiple**: views divided by that
Page's own recent median. Anything above 3x is a signal. Anything below
1.5x is that Page's normal day and it teaches you nothing, no matter how
big the number looks.

Collect Pages **within about 10x of the user's own size**. A formula that
works at 2M followers often works because it is at 2M followers.

That logic holds on Facebook for a reason Meta itself states: Feed scores
about 500 posts per visit, and in Q2 2026, 36.6% of US Feed views came from
in-Feed recommendations of accounts people do not follow (Meta Widely
Viewed Content Report). A small Page beating its own median by 10x is not
a follower-count artefact; it is the Reel. Note the limit, though: Meta
publishes no numeric ranking weights, no test-audience size, and no
threshold for wider distribution. The multiple is a heuristic for what to
copy, not a model of the Feed.

One Facebook-specific warning before you collect anything: the March 2026
originality update means **copy the formula, never the footage**. A swipe
file is for hook shapes, structures, lengths and cut patterns. Re-uploading
somebody else's Reel, or making low-value changes to it like adding
borders, inserting captions or changing the speed, is exactly what Meta
deprioritises — and a Page that keeps posting primarily unoriginal content
may be deemed non-recommendable and demonetized (Meta Newsroom, 12 Mar
2026). Attribute every row in the swipe file to the Page it came from.

## Step 1: pick the Pages

Ask the user for 6 to 12 Pages, or propose them and get approval:

- **4 direct** - same niche, same offer, slightly ahead. For Nebula Audio:
  dark folk / Nordic folk, dark country, hard rock and dark jazz Pages.
- **4 adjacent** - different niche, same audience. This is where formats
  get borrowed from before anybody in the niche has them.
- **2 to 4 outsized** - much bigger Pages, for format only, never for
  cadence or tone.

Also ask them to open their own **Saved items** (`saved list` via the CLI,
or Saved in the app). It is the fastest and most relevant corpus that
exists and it is already filtered by their taste.

Seed the list with the CLI before browsing: run `pages inspiration niche
--recommendation-type top_creators` and `top_content` for the Nebula Audio
Page (ID 1078739355327299), plus `content-ideas` and `trending-topics`,
and use what Facebook itself recommends as the starting shortlist — then
read the Reels themselves in the app or browser.

## Step 2: go and look

Use the CLI commands above plus whatever browsing tool this session
actually has. There is no scraping route and there does not need to be,
because the volume is small enough to read.

**Rules that are not negotiable:**

- **Never log into Facebook on the user's behalf and never ask for a
  password.** If a page needs a login, the user is the one who is already
  logged in. Drive their browser with them present, or ask them to paste.
- **This is reading, not scraping.** Ten Pages, a dozen Reels each, at
  human speed. Automated collection at volume violates Facebook's Terms
  and Community Standards (spam / inauthentic behaviour) and gets accounts
  restricted — Meta's own rule is behaviour-based, not a number: it does
  not allow "posting, sharing, engaging with content or creating accounts,
  Groups, Pages, Events or other assets, either manually or automatically,
  at very high frequencies," and may restrict accounts "acting at lower
  frequencies when other indicators of Spam or signals of inauthenticity
  are present." Do not build a crawler, do not use a scraping service, and
  do not loop this in the background.
- **Copy the formula, never the video.** The hook shape, the structure, the
  length, the pattern of cuts. Not their script, not their voice, not their
  edit. Attribute every row in the swipe file to the Page it came from.
  Never pass another creator's post off as the Page's own.

**What to capture per Reel**, in the creator's own words:

| field | notes |
| --- | --- |
| page | Page name |
| followers | from the Page |
| median | eyeball the last 12 Reels and take the middle view count |
| views | this Reel |
| hook | the first line, spoken or on screen, verbatim including bad grammar |
| on-screen | the first text card, if different |
| length | seconds |
| cta | what they asked for at the end |

Median is the important one. Without it you are back to ranking by
follower count, which is the thing this skill exists to stop. For the
user's **own** Page, do not eyeball the median: pull it from `pages posts
list` / `pages posts get`, which return per-post views. For other Pages,
the median and views come from reading the Page in the app — the CLI does
not expose them — and if a view count is not visible, leave the row
unranked rather than inventing one.

**When Facebook will not show you enough:** the same hook grammar runs on
YouTube Shorts, where view counts and transcripts are public and no login
is involved. It is a legitimate second corpus, and the spoken hook is
easier to get:

```bash
# view counts for a channel's shorts
python3 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@HANDLE/shorts" > channel.json

# the spoken first line of one short, from its auto-captions
python3 -m yt_dlp --skip-download --write-auto-subs --sub-langs "en.*" \
  --sub-format json3 -o hook "https://www.youtube.com/watch?v=VIDEO_ID"
```

Take every caption word with a timestamp under 3.0 seconds. That is the
hook, as said, not as written.

## Step 3: rank it

Fill a tab-separated file with a header row and run the script:

```
page	followers	median	views	hook
Nebula Audio	3243	1100	41200	nobody tells you your first 30 reels are supposed to flop
```

```bash
python3 swipe.py captured.tsv --out ~/.claude/facebook/swipe.md
```

It computes the outlier multiple, names the hook formula using the same 26
formulas `/fb-reel` writes from, scores each hook with `hookscore.py`
(from `../fb-reel`, so the fb- pack is self-contained), and prints what
separates the top third from the bottom third.

## Step 4: say what it means, carefully

Report three things and no more:

1. **Which formulas over-index** in the top third, with counts. Two
   formulas appearing four times each across six Pages is a finding. One
   appearing twice is not.
2. **What the top third have in common structurally** that the bottom
   third do not: hook length, whether the payoff is visual, whether the
   first frame moves, where the ask is.
3. **The unclassified rows.** Every hook the classifier could not name is
   either noise or a formula that is not in `hooks.json` yet. Read them by
   hand. This is the most valuable column in the output and it is the
   reason the script prints the count.

Then state the sample size and the confidence in plain words. Forty Reels
across six Pages supports a claim. Twelve does not, and saying so is the
difference between research and horoscopes. And state the data limit
plainly: if competitor multiples could not be computed because Facebook
does not expose other Pages' view counts through the CLI, say which rows
are ranked on formula alone and which on a true multiple.

## Step 5: turn it into something to shoot

For the top three formulas, write **the user's version**: their own story,
their own number, in the shape that is working. Hand each one to `/fb-reel`
with the formula id already chosen.

Never hand back "make a Reel like this one". Hand back a hook line they
could say tomorrow.

## Output

```
SWIPE  ·  38 Reels  ·  7 Pages  ·  baseline: Page median

OUTLIERS (above 3x)
  38.4x  hook 86  #3  Nobody Tells You   Nebula Audio   412,000  (median 10,700)
  11.2x  hook 79  #9  The Steal          @acct_c        180,000  (median 16,100)
  ...

WHAT IS OVER-INDEXING
  #3 Nobody Tells You   x5 in the top third, 0 in the bottom
  #2 Negative Command   x4
  median hook length    8 words up top, 19 at the bottom

UNCLASSIFIED (6)
  Two of these are the same shape and it is not in hooks.json: a hook that
  opens on someone else's comment read out loud. Worth adding.

YOUR VERSION
  #3  "Nobody tells you the first 20 songs are supposed to flop."
  ...
```

Write the swipe file to `~/.claude/facebook/swipe.md`. `/fb-reel` and
`/fb-plan` both read it, which is the point: after this runs once, the
rest of the pack is working from the user's own evidence instead of from
defaults.

Nothing is posted, followed, liked or messaged by this skill. It reads.
