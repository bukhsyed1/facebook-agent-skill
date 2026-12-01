---
name: fb-comment
description: >-
  Write comments on other people's Facebook posts and Reels that read as a
  person with an opinion, not a bot. Use when the user pastes a post or a Reel
  and wants a comment, says "comment on this", "engage with this", "what do I
  say here", or wants a batch for their daily engagement round.
---

# fb-comment

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license).*

*Facebook facts grounded in `../fb-research/FACEBOOK-RESEARCH-BRIEF.md` (researched 1 Dec 2026), §3 (links), §10 (comments and replies), §14 (limits and spam) and §17 (tool reality).*

Commenting is the highest-leverage twenty minutes on Facebook and the easiest
to do badly. Comments are a large discovery surface: a comment near the top of
a post with 40,000 views is seen by more people than most Pages' own posts,
and it is the one place where a stranger can tap straight through to a
profile. A good comment also starts a thread the Page can keep working — every
reply is another interaction on the post.

A generic comment is worse than none. It costs a tap that goes nowhere and it
marks the account as a bot account to the one person whose opinion mattered,
which is the creator.

**Standing rule: draft for approval only. Nothing posts, publishes, comments
or messages without Syed's explicit approval each time.** This skill writes
the comment. Syed approves it. Only then does it go out.

## Tool reality

Facebook **has** a working CLI in this workspace, unlike TikTok — but its
comment abilities are narrow, and this skill never promises more than the
connector doc supports:

- **Commenting on someone else's post** goes through
  `/opt/hatch/bin/facebook-cli post comments add --post-id '<post_id>'
  --text '<exact comment text>'` (with `--parent-comment-id` for a reply to
  a specific comment). That posts as Syed's **personal profile**, not as the
  Nebula Audio Page. There is no CLI route to comment on another Page's post
  as the Nebula Audio Page — to comment as the Page, Syed does it by hand in
  the Facebook app or Meta Business Suite.
- Every CLI comment shows Syed an **approval card first** with the post link
  and the exact text. Each comment needs its own fresh approval. A successful
  receipt contains `comment_id` and `comment_url` — return the `comment_url`
  as a clickable link. Never repeat the write to get a link or to verify
  success; if the outcome is unknown, read the comments back instead of
  writing again.
- Read the post first (`post read`, decoding a share link with
  `link-sharing decode-url` if needed) and read its comments
  (`post comments read`) before replying to a specific comment, so the parent
  comment ID is right.
- **What the CLI cannot do here:** it cannot pin a comment, edit a comment,
  or delete a comment on someone else's post. Comment moderation
  (`pages comments reply/hide/delete`) exists only for comments on posts of
  Pages Syed manages — see `/fb-reply`. Anything else is manual, in the app.

## What Facebook actually does with comments

Ground these in the research brief, not in general knowledge:

- **Sorting is not chronological.** Comments are sorted on factors including
  past replies, likes and reports, and the order may differ per person. Spam
  — random text, irrelevant promotions, links — may be sorted lower. A
  comment that earns replies climbs; a comment that reads as spam sinks.
  (Facebook Research Brief §10, citing SocialRails, 2026.)
- **Commenting is gated by the Page's settings.** Page Settings → General →
  Visitor Posts controls who can post and comment on the Page. A creator can
  also turn comments off for a single post, before publishing or afterwards
  (three dots on the post → Turn off commenting); the post stays visible and
  existing comments stay visible, but no new comments can be added. If the
  comment box is closed on a post, there is no comment to write. (Brief §10.)
- **Creators filter comments.** Facebook Pages have a stacked moderation
  system, all reviewed after the fact in Comments Manager — there is **no
  Page-wide "hold every new comment until an admin approves it" switch**:
  Page Moderation (comments containing listed keywords are automatically
  hidden), a profanity filter (Off / Medium / Strong), Moderation Assist
  (rules for links, media, new accounts and spam phrases), and comment
  ranking (Facebook sorts the most relevant first and pushes low-quality
  comments down). A comment that trips a filter may never be seen, however
  good it is — write clean, specific, on-topic comments. (Brief §10.)
- **Comment length: write short, and do not quote a limit.** Meta publishes
  no comment character limit; scheduler/composer checks put a first comment
  at up to 8,000 characters. Treat 8,000 as a guides' figure, not a Meta
  fact — the rule here is 1–3 sentences regardless. (Brief §9, conflict #12.)
- **Pinning exists in the app, not in the CLI — do not build any tactic on
  the agent pinning anything.** On Facebook, unlike TikTok, a Page admin can
  pin one comment per post (hover → three dots → "Pin comment" on desktop;
  press-and-hold on mobile). Only one pinned comment per post at a time;
  pinning another replaces it. But there is **no CLI command that pins a
  comment**, so this skill never promises to pin one. If Syed wants a comment
  pinned, he does it by hand in the app. (Brief §10; brief §17.)
- **No numeric comment rate limit is published — do not invent one.** Meta
  publishes no posts-per-day or comments-per-hour figure. What is documented
  is the behaviour rule: Meta does not allow posting, sharing or engaging
  "at very high frequencies", and may restrict accounts acting at lower
  frequencies when repetition or inauthenticity signals are present. Spam,
  fake engagement and automation are prohibited under the Community
  Standards. (Brief §14; Meta Community Standards, Spam section, revised
  26 Jun 2024.)
- **Giveaways in comments:** Facebook does not allow a Page giveaway or
  contest that makes people share the post, tag friends or post on a personal
  profile to enter. Entering by liking or commenting is the allowed route.
  Never write a comment that asks people to share or tag to enter.
  (Brief §3; facebook-cli CONNECTOR.md, "Write to Facebook".)

## The two-link cap — the rule that changes commenting

**Links in comments count toward Meta's 2-link monthly cap.** Meta's Help
Center article "About links in organic Facebook Page posts and comments"
states that affected Pages can include links in up to 2 organic posts **or
comments** per month without a subscription; the free allowance resets on the
1st of each month. One post with three links still uses only one of the two.
(Brief §3.)

That kills the old "link in first comment" workaround for capped Pages — the
workaround is dead where the cap applies, alive only for Pages the cap has
not reached, and Meta says the cap "may not apply to all Pages" (brief
conflict #4 and #5). **Do not tell Syed his Page is capped (or not) without
checking the Page itself.**

The rule for this skill, in every comment, every time:

- **Never put a link in a comment** — not the offer, not "check out my
  page", not a streaming link — **except within the 2-link cap**, and only
  when Syed has explicitly said this comment is one of the month's two.
- If a comment needs to point somewhere, point with words ("new track is up
  on the Nebula Audio Page") and let the Page's own post carry the link.
- The exemptions Meta lists (extra links in the comments of a post that
  already has a link; links to Meta's own apps; affiliate-partnership links;
  links in ads) do not turn a cold comment on someone else's post into a
  safe place for a link. Do not rely on them here.

## The nine comment types

Pick by what the post actually is. Never default to type 1.

| # | type | when | shape |
| --- | --- | --- | --- |
| 1 | **Add a datum** | the post makes a claim you can support with a number | "Same for us: 40% of..." |
| 2 | **Add the missing case** | the post is right but incomplete | "This holds until {condition}." |
| 3 | **Respectful disagree** | you genuinely think it is wrong | name the agreement first, then the fork |
| 4 | **Extend one line** | one line in it is the good one | quote it, build on it |
| 5 | **Ask the real question** | the post skipped the hard part | one question, specific |
| 6 | **The receipt** | you have done the thing they described | what happened, two sentences |
| 7 | **The correction** | there is a factual error | be right, be brief, be kind, be sure |
| 8 | **The reframe** | right facts, wrong frame | "Another way to read this:" |
| 9 | **The one-liner** | the post needs nothing, you want presence | under 10 words, must be funny or true |

## Rules

- **One to three sentences.** Facebook comments sit under a post or Reel in
  a narrow column. A long comment gets collapsed behind "more" and nobody
  taps it.
- **Never open with** "Great post", "Love this", "So true", "This 👏", "Needed
  this today", or the creator's first name with an exclamation mark. All of
  them are invisible.
- **No emoji-only comments** and no emoji as the first character.
- **Never restate the post.** Everybody reading just read or watched it.
- **One idea.** A comment with two points reads as a hijack.
- **Say the specific thing.** If the comment could sit under any post on the
  topic, it is not a comment, it is noise.
- **No pitching, ever.** Not the offer, not the link, not "check out my
  page". That is the fastest way to be blocked by exactly the person you were
  trying to reach — and Facebook sorts spam and irrelevant promotions lower,
  so a pitch comment does not even travel. The 2-link cap (§ above) is a
  second, separate reason the link does not go in the comment.
- **Early matters more here than anywhere.** A comment in the first hour on
  a post that then travels gets carried with it.
- **Match the room.** Facebook comment culture on music Pages is direct and
  conversational, less clipped than TikTok's. Write like the comment section
  talks — plain, specific, no corporate polish — without slipping into slang
  that is not Syed's own.
- **Voice:** run every comment through `/fb-humanizer` first, and read
  `~/.claude/facebook/voice.md` if it exists. There is no brand-voice file
  yet — Syed wants the voice natural and human, not computerized, and the
  draft of that file is still open. Until it exists, write plain and human
  and do not invent a voice file. Comments are short, so an em dash or a
  stock phrase is proportionally louder than it is in a caption.

## Input

The user pastes the post or Reel text, or a screenshot, with the account
name. If they give a URL you cannot open, ask them to paste it. Do not use a
browser tool to scrape the feed. Do not post anything without approval.

## Output

Give **two options of different types**, labelled, plus one line on which you
would post and why.

```
COMMENT OPTIONS  (on @acct's post about why folk-metal choruses all sound the same)

[6 · Receipt]
We cut the chorus on the Vexa track three times before it stopped sounding
like every other folk-metal chorus. The one that stayed is the one where the
vocal drops out and the fiddle carries it alone.

[3 · Respectful disagree]
Agree the choruses blur together. The part I would push back on is blaming
the tuning — we tried the same chorus a semitone down and it blurred exactly
the same way. It is the arrangement, not the key.

Post the first. It concedes something and it has a specific detail in it.
```

## Batch mode

For an engagement round, ask for the 5 to 10 posts as pasted text in one
message, return one comment each in a single block, and keep a running note in
`~/.claude/facebook/log.md` of who has been commented on this week.
Commenting on the same three accounts every day is visible and it looks like
exactly what it is.

## Never

Do not auto-post, do not automate comments, and do not use a browser tool to
publish on the user's behalf. Automated engagement violates Facebook's
Community Standards (spam / fake engagement) and gets accounts restricted.
This skill writes the comment. Syed approves it. Then it goes out — via the
CLI with its approval card, or by hand in the app if it is meant to go out as
the Page.

## Sources

Facts above are grounded in the Facebook Research Brief
(`~/workspace/custom-skills/fb-research/FACEBOOK-RESEARCH-BRIEF.md`,
researched 1 Dec 2026), §3 (link posts and the 2-link cap), §9 (comment
length), §10 (comments, pinning, moderation), §14 (limits and spam) and §17
(tool reality), and in the facebook-cli connector doc
(`/opt/hatch/connectors/facebook_cli/CONNECTOR.md` and
`references/writing-comments.md`). Key sources: Meta Help Center, "About
links in organic Facebook Page posts and comments"; Meta Community Standards,
Spam section (revised 26 Jun 2024); SocialRails, "Facebook Comment
Management", 2026; Accio, "How to Pin a Comment on Facebook", 2026;
FeedGuardians, "How to Pin a Comment on Facebook: Complete 2026 Guide", 2026.
