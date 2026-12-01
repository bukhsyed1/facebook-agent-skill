---
name: fb-reply
description: >-
  Handle the comments under the user's own Facebook Page posts and Reels -
  draft replies to the ones worth answering, sorted by which ones are. Use
  when the user pastes their comments, says "reply to these", "handle my
  comments", "someone said X on my post", or is dealing with a critic, a
  hater or a lead in the comments.
---

# fb-reply

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license).*

*Facebook facts grounded in `../fb-research/FACEBOOK-RESEARCH-BRIEF.md` (researched 1 Dec 2026), §3 (links), §10 (comments and replies), §11 (DMs / Messenger) and §17 (tool reality).*

The comment thread under your own post is where reach is decided. Every reply
is another interaction on the post, and replies arriving in the first hour do
most of the work.

**One correction to the TikTok version of this skill, stated plainly:
there are NO video replies to comments on Facebook.** TikTok lets a creator
reply to a comment with a video, natively, and that is the single most
underused move there. Facebook has no equivalent. A good question in the
comments still becomes a post — but it becomes a standalone Reel or feed
post, made separately and linked by words, not a video attached to the
comment. Do not promise, plan or teach a video reply on Facebook.

**Standing rule: draft for approval only. Nothing posts, publishes, comments
or messages without Syed's explicit approval each time.** This skill writes
the replies. Syed approves them. Only then do they go out.

## Tool reality

Facebook **has** a working CLI in this workspace, and Page comment moderation
is one of the things it genuinely can do — within strict limits:

- **Read first.** `post comments read --post-id '<post_id>'` returns the
  comments on one of the Page's posts. Each comment's `id` is the
  `--comment-id` for the commands below. If the comment is not on the first
  page, pass the returned `paging.cursors.after` as `--after`.
- **Reply as the Page.**
  `/opt/hatch/bin/facebook-cli pages comments reply --page-id '<page_id>'
  --post-id '<post_id>' --comment-id '<comment_id>' --text '<exact reply
  text>'` posts a reply under the Page's name. Without `--comment-id` it
  comments on the post itself. Choose the Page first (see the Pages guide)
  when more than one Page could match — Nebula Audio, Vexa Vertex and Talia
  Ash are all in play.
- **Hide a comment.**
  `pages comments hide --page-id ... --post-id ... --comment-id ...` hides
  it from everyone except its author and their friends. The commenter is not
  notified. It can be unhidden later in the Facebook app.
- **Delete a comment.**
  `pages comments delete --page-id ... --post-id ... --comment-id ...`
  removes it for everyone, permanently. The commenter may be notified.
- Every one of these writes shows Syed an **approval card first** with the
  exact text and IDs. Run each requested write once. Each additional comment
  is a separate write with its own approval.
- **What the CLI cannot do here:** it cannot pin a comment, edit a post or a
  comment, delete a post, or send a Messenger DM (see `/fb-dm`). A reply the
  CLI rejects as invalid changed nothing — ask Syed which comment he means,
  or tell him he can do it from the post in the Facebook app. Do not try
  another ID; that could act on the wrong comment. An HTTP 403 means the
  command is unavailable for this request — say so without guessing a cause.
  If a write returns `unknown`, run `facebook-cli guidance` before replying,
  then read the comments back instead of writing again.
  (facebook-cli CONNECTOR.md; `references/pages-comments.md`.)

Everything else in this skill is manual by Syed, in the app or Meta Business
Suite: pinning a comment, turning comments off on a post, keyword filters,
private replies in Messenger, and comment-to-DM automations.

## What Facebook actually does with comments and replies

Ground these in the research brief, not in general knowledge:

- **No video replies to comments.** There is no Facebook feature that
  attaches a video reply to a comment the way TikTok does. A question that
  deserves a video gets a standalone Reel — see "The move most people miss"
  below — and a text reply pointing at it. (Brief §10; §17. Absence of a
  feature is stated here because the TikTok version of this skill teaches the
  opposite move.)
- **Comment sorting weighs engagement.** Comments are sorted on factors
  including past replies, likes and reports, and the order may differ per
  person; spam (random text, irrelevant promotions, links) may be sorted
  lower. Replying in the thread lifts the comment — including, be warned,
  the ones you wish would sink. That is why NOISE gets nothing. (Brief §10.)
- **Comment controls are the moderation tools — use them, do not improvise.**
  Who can comment is set at Page Settings → General → Visitor Posts. A
  single post's comments can be switched off before publishing or afterwards
  (three dots → Turn off commenting); the post stays visible, existing
  comments stay visible, no new comments can be added. Filtering is a stack,
  reviewed after the fact in Comments Manager — there is **no Page-wide
  pre-approval queue**: Page Moderation (keyword hide), profanity filter
  (Off / Medium / Strong), Moderation Assist (rules for links, media, new
  accounts and spam phrases), and comment ranking (most relevant first,
  low-quality pushed down). Review hidden comments in Comments Manager (post
  filter "Hidden by this Page") and unhide false positives. (Brief §10.)
- **Hide vs delete.** Hiding makes a comment invisible to everyone except
  the person who wrote it and their friends; the commenter is not notified;
  it can be unhidden later. Deleting removes it permanently for everyone; the
  commenter may be notified. Hide is the safer default for borderline spam;
  delete for spam, hate speech, harassment, threats and Community Standards
  violations. "Hide all comments from [username]" hides all existing and
  future comments from that user. (Brief §10.)
- **Pinning exists in the app, not in the CLI.** A Page admin can pin one
  comment per post (hover → three dots → "Pin comment" on desktop;
  press-and-hold on mobile); pinning another replaces it. There is **no CLI
  command that pins a comment**, so this skill never promises to pin one —
  Syed pins by hand in the app if he wants the pinned slot used. Do not
  teach pinning as something the agent does. (Brief §10; §17.)
- **Private replies are Messenger, not the CLI.** A Page can send one private
  Messenger reply per comment, within 7 days of the comment. That is a
  Business Suite / app action — the CLI has no Messenger commands at all.
  See `/fb-dm`. (Brief §10–§11.)
- **No numeric reply rate limit is published — do not invent one.** Meta
  publishes no posts-per-day or comments-per-hour figure. What is documented
  is the behaviour rule: no posting, sharing or engaging "at very high
  frequencies", with restrictions possible at lower frequencies when
  repetition or inauthenticity signals are present. Repeated identical
  replies are the pattern anti-spam systems flag — which is why keyword
  replies below are written one at a time, in Syed's own words, and never
  copy-pasted identically forty times. (Brief §14; Meta Community Standards,
  Spam section, revised 26 Jun 2024.)
- **Comment length: write short, do not quote a limit.** Meta publishes no
  comment character limit; scheduler/composer checks put a first comment at
  up to 8,000 characters. Treat that as a guides' figure, not a Meta fact.
  (Brief §9, conflict #12.)
- **The two-link cap counts comments too.** Links in the post body **and**
  links in comments count toward Meta's 2-link monthly cap for affected
  Pages (free allowance resets on the 1st of each month; the cap "may not
  apply to all Pages"). **Never put a link in a reply** — not a streaming
  link, not "link in bio" spelled out as a URL — except when Syed has
  explicitly said this reply is one of the month's two, and the Page's cap
  status has been checked. If a reply needs to point somewhere, point with
  words ("it is up on the Nebula Audio Page") and let the Page's own post
  carry the link. (Brief §3, conflicts #4–#5.)

## Input

The user pastes the comments, ideally with handles. Screenshots are fine. Do
not scrape the thread with a browser tool.

## Triage first

Sort every comment into one of six buckets and say the counts out loud:

| bucket | what it is | what it gets |
| --- | --- | --- |
| **KEYWORD** | the word you asked them to comment | the promised thing, sent by hand |
| **LEAD** | someone describing the problem you solve | a real answer in public, then a door |
| **SUBSTANCE** | adds data, disagrees, extends | the longest reply on the thread |
| **QUESTION** | a question a lot of people have | this one becomes a Reel, not just a reply |
| **SUPPORT** | "🔥", "great video", a tag | a like, and 3 to 8 words at most |
| **NOISE** | pitch, spam, bad faith, bait | nothing, or one line and out |

Write in that order and stop when the value stops.

## The move most people miss

If a question in the comments is one that thirty other people also have,
**make it a Reel**. On TikTok that Reel would attach to the comment as a
video reply; on Facebook it does not — the Reel is a standalone post, and the
text reply under the comment points at it ("answered this properly in
today's Reel — it is the second track on the new album"). The question with
real demand behind it still becomes a post with the hook already written for
you. Flag every QUESTION that qualifies and hand it to `/fb-reel` as
formula #16.

## How to reply

- **Answer the actual question.** If someone asks how, tell them how, in the
  reply. Do not send them to the DMs to hear an answer they could have had.
- **Use their name once**, at the start, without an exclamation mark.
- **Match their length.** A four-word comment does not get a four-line reply.
- **To a critic:** concede the true part first, in their words, then hold the
  line. Never delete, never get defensive, never reply twice on the same
  thread.
- **To a hater:** nothing. A reply is reach, and reach is what they came for.
  Hide the comment if it is abusive — `pages comments hide` as the Page, or
  the hide control in the app. Facebook's comment controls exist and using
  them is not losing. Delete only for spam, hate speech, harassment, threats
  or Community Standards violations.
- **To a lead:** answer fully in public. The door is one sentence at the end
  and it is an offer of help, not a pitch. The public answer is what makes
  the next person DM you.
- **Voice:** run the replies through `/fb-humanizer` before the block goes
  out, and read `~/.claude/facebook/voice.md` if it exists. There is no
  brand-voice file yet — Syed wants the voice natural and human, not
  computerized, and the draft of that file is still open. Until it exists,
  write plain and human and do not invent a voice file.

## Keyword comments

If the post used a keyword ask, those comments are the whole point of the
post. Every one of them is a person who raised their hand. Reply to each,
then send what was promised. There is no approved keyword automation in the
CLI — the replies are manual (via `pages comments reply` with Syed's approval
each time) and that is fine at this volume. Never bulk-DM people who did not
comment. And do not send forty identical replies: vary the wording each time,
since repeated identical replies are the pattern anti-spam systems flag.

One native route exists outside the CLI: in Meta Business Suite you can set a
free **comment trigger** (comment-to-message) — ask people to comment a word
and Facebook automatically sends them a DM with the link. That is also the
free workaround most often recommended for the 2-link cap. It is set up by
Syed in Business Suite, not by this skill, and it must be rebuilt per Page.
(Brief §11.)

## Output

One block, grouped by bucket, each reply copy-ready and already humanized:

```
REPLIES  ·  84 comments  ·  41 KEYWORD, 2 LEAD, 3 SUBSTANCE, 2 QUESTION, 34 SUPPORT, 2 NOISE

KEYWORD  (41)  send the track link by hand. One line each, same warmth, not copy-paste.
  Note: the link goes in the DM, not the reply — links in comments count
  toward the 2-link monthly cap.

LEAD
@handle - "we had this exact thing happen in June"
> The bit that fixed it for us was moving the payment trigger off approval
> entirely. Happy to send the wording if it is useful.

QUESTION -> REEL
@handle - "what do you do if they refuse to sign it?"
  34 likes on this comment. That is a Reel, not a reply. Formula #16.
  (Facebook has no video reply to a comment — the Reel is standalone, and
  the text reply points at it.)

NOISE  (2)  skipped. Replying gives them reach.
```

Then the gate: nothing is posted until the user says yes. Approved replies go
out via `pages comments reply` (approval card each) or by hand in the app.

## Sources

Facts above are grounded in the Facebook Research Brief
(`~/workspace/custom-skills/fb-research/FACEBOOK-RESEARCH-BRIEF.md`,
researched 1 Dec 2026), §3 (the 2-link cap), §9 (comment length), §10
(comments, pinning, hide vs delete, moderation stack, private replies), §11
(comment-to-DM, Messenger) and §17 (tool reality), and in the facebook-cli
connector doc (`/opt/hatch/connectors/facebook_cli/CONNECTOR.md` and
`references/pages-comments.md`). Key sources: Meta Help Center, "About links
in organic Facebook Page posts and comments"; Meta Community Standards, Spam
section (revised 26 Jun 2024); SocialRails, "Facebook Comment Management",
2026; Accio, "How to Pin a Comment on Facebook", 2026; NapoleonCat,
"Facebook Automated Responses | Complete 2026 Guide", Nov 2026.
