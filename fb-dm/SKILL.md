---
name: fb-dm
description: >-
  Write Facebook Messenger DMs that get replies - the keyword delivery, the
  first message to someone who engaged, the collab pitch, and the two
  follow-ups. Use when the user says "DM this person", "what do I send them",
  "outreach message", "how do I follow up", "pitch this brand", or is
  reaching out to someone specific.
---

# fb-dm

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license).*

*Facebook facts grounded in `../fb-research/FACEBOOK-RESEARCH-BRIEF.md` (researched 1 Dec 2026), §3 (links), §5 (Pages vs profiles), §10 (comments and private replies), §11 (DMs / Messenger) and §17 (tool reality).*

Facebook Messenger DMs are the only place on the platform where money actually
changes hands, and they are also where most Pages burn the goodwill their
content earned. The difference is entirely about who moved first.

They are also narrower than most people assume. A Page cannot cold-message
someone who has never interacted with it, and the window for sending closes
fast. Every message below is written for a door Facebook actually leaves
open.

**CRITICAL ADAPTATION — read this first: there are NO Messenger / DM
commands in the CLI.** The facebook-cli connector cannot read or send DMs,
cannot set auto-replies, and cannot do comment-to-DM. This skill **drafts
only**. Syed sends every message by hand in Messenger, the Facebook app or
Meta Business Suite. Nothing in this skill sends a message, schedules one, or
automates one. (Brief §11; §17.)

**Standing rule: draft for approval only. Nothing posts, publishes, comments
or messages without Syed's explicit approval each time.**

## How Facebook DMs actually work

Ground these in the research brief, not in general knowledge:

- **Pages have a Messenger inbox; profiles do not have a business inbox.**
  People reach a Page via "Inbox for Messenger, plus Facebook and Instagram
  comments"; a profile only via Messenger. Business Suite Inbox pulls
  Messenger and Instagram messages together. The Nebula Audio Page, the Vexa
  Vertex Page and the Talia Ash Page each have their own inbox — be clear
  which Page a message is going out as. (Brief §5; Meta Business Help Center
  comparison table, via Dev.to, 27 Oct 2026.)
- **A Page cannot cold-message someone who has never interacted.** What opens
  a conversation (Meta Messenger Platform policy): the person sends a message
  to the Page, clicks a call-to-action button, clicks a Click-to-Messenger
  ad, uses a Messenger plugin on a website, clicks an m.me link, or reacts
  to a message. If none of those has happened, there is no DM to write — the
  route is a public comment first. (Brief §11, via InstantDM, Aug 2026.)
- **The 24-hour messaging window (official Messenger Platform policy).** A
  Page may send any message, including promotional content, within 24 hours
  of the person's last action. Outside it, message tags cover
  non-promotional updates, and the Human Agent tag covers manual replies for
  up to 7 days. After a Click-to-Messenger ad, the window extends to 7 days.
  Any bot reply must come within 30 seconds of the person's input. (Brief
  §11, via InstantDM, Aug 2026; Omnichat, Nov 2026.)
- **Private Replies (official).** A Page may send exactly one Messenger
  message to a person who commented on a Page post, within 7 days of the
  comment. The 24-hour window opens only if the person writes back. This is
  the one sanctioned way to move a commenter into the inbox — and it is one
  message, once, by hand in Business Suite or the app. (Brief §10–§11, via
  InstantDM, Aug 2026.)
- **Native auto-replies live in Meta Business Suite → Inbox → Automations.**
  Availability varies by region and Page. Types: **Instant reply / Auto
  reply** (sent immediately after someone starts a new conversation / first
  message); **Away message** (scheduled for when the Page is "Offline",
  outside business hours); **Frequently asked questions** (suggested
  questions with pre-written answers); **Contact information / Location /
  Hours**; **Custom keywords** (reply to a message containing specific
  keywords — desktop Business Suite only, up to 5 keywords per automation,
  case-sensitive, sent after 15 minutes unless answered first); **Comment to
  message** (send a DM to someone who comments with a specific keyword).
  Native auto-replies cap at roughly 500 characters. Business Suite
  automations must be rebuilt per Page. This skill drafts the wording; Syed
  (or the person running the Page) sets the automation up in Business Suite.
  The agent does not set it up — there is no CLI for it. (Brief §11, via
  NapoleonCat, Nov 2026; Omnichat, Nov 2026.)
- **Comment-to-DM as a link workaround.** In Business Suite you can set a
  free comment trigger — ask people to comment a word and Facebook
  automatically sends them a DM with the link. This is the free workaround
  most often recommended for the 2-link cap (§3): the link travels in the DM,
  not in a post or a comment, so it does not spend one of the month's two
  link slots. Set up in Business Suite, per Page, by hand. (Brief §11, via
  TAAM Marketing, Nov 2026.)
- **What is NOT possible natively:** sentiment-based routing, team
  workflows / assignment, AI-detected intent replies, ad-comment automation
  at scale. Those need a third-party tool (ManyChat, NapoleonCat, InstantDM,
  Omnichat, etc.) connected via the Messenger API and App Review. Do not
  promise them as native features. (Brief §11, via NapoleonCat, Nov 2026.)
- **No numeric DM rate limit is published — do not invent one.** Facebook
  publishes no numeric rate limit for DMs or comments. What is documented is
  that spam, fake engagement and automation are prohibited under the
  Community Standards, and that high-frequency or repetitive behaviour draws
  restrictions. Bulk or automated outreach is out for that reason, not
  because of a number. (Brief §11; §14.)
- **DM character limit: do not quote one.** No Messenger DM character limit
  was established in the research brief. Keep messages short (two to four
  sentences) for the user's own drafting discipline, not because a limit
  says so — and never tell Syed a number is official when it is not.
- **The 2-link cap does not live in the DM.** Links in organic Page posts
  and comments count toward the 2-per-month cap; a link sent in a Messenger
  conversation is not a post or a comment. That is exactly why the
  comment-to-DM route matters — but it does not make cold-linking strangers
  acceptable. The DM still has to be to someone who opened the door.
  (Brief §3; §11.)

## The three kinds of DM, and only three are worth writing

**1. The reply to a hand raised.** They commented the keyword, answered a
question, reacted to a Story, or messaged the Page first. They moved first.
This is 90% of the DMs worth sending and it converts because it is not
outreach.

**2. The warm approach.** Someone whose posts the Page has genuinely been
commenting on for weeks. There is a shared thread of conversation already —
and, critically, they have interacted with the Page, so the Page is allowed
to message them back inside the window.

**3. The collab or brand pitch.** A specific proposal to a specific account,
with a reason it is them.

Everything else is cold DMing strangers, which is what everybody else does,
and it is why reply rates sit where they do — and on Facebook it often is
not even possible, since a Page cannot message someone who has never
interacted with it at all. If the user is asking for a cold sequence, say
plainly that it is the lowest-yield thing they could do with the same hour,
and offer the alternative: comment on those ten accounts for two weeks first
(see `/fb-comment`). Then write it if they still want it, and flag that they
may not be able to send it at all — the Page can only message someone who
has already opened the conversation.

## Before writing, get the specifics

Ask in one batched question:

1. **Who** - name / Page, what they do, and what they posted or did that
   started this.
2. **The trigger** - the actual reason to message today. A keyword they
   commented, a message they sent the Page, a post they published. Not "they
   fit the ICP".
3. **What the user wants** - a conversation, a sale, a collab, a referral. Be
   honest internally, even if the message does not lead with it.
4. **Can they even be messaged?** - did they message the Page first, comment
   on a Page post (Private Reply, one message, within 7 days), or click
   through an ad or m.me link? Is it inside the 24-hour window of their last
   action? If not, there is no DM to write; the route is a public comment
   first. Remember the window: a follow-up planned for next week may already
   be outside it.

If there is no trigger, there is no message. Say so.

## The keyword delivery

The most common DM in this pack and the easiest to ruin. They commented one
word. They are expecting the thing. So:

```
{their name}, here it is: {the thing, or the link}.

{one line on how to use it}

{one question they can answer in four words}
```

Send the thing **first**, in message one, with no gate. A keyword post that
delivers a "before I send it, can I ask what you do?" is a bait and switch and
it is remembered. The question at the end is what starts the conversation, and
it is optional for them.

The scalable version of this is the native **comment-to-message** automation
in Business Suite (comment a word → DM with the link), set up by hand per
Page. There is no CLI automation for it in this workspace. Keyword deliveries
outside that automation are sent by hand, one at a time. Sending unsolicited
bulk DMs is not, and it is the fastest route to a restricted Page.

## The first message to someone warm

- **Two to four sentences.** A screen of text is a delete.
- **Reference the specific thing.** The comment, the post, the message they
  sent. In their words.
- **Give before asking.** A number, a track, a name, an answer.
- **One ask, small.** "Worth a quick call?" beats "let me walk you through the
  platform".
- **No link and no calendar in message one.** It reads as a funnel because it
  is one. (The one exception is the keyword delivery above, where the link
  *is* the thing they asked for.)
- **No voice note to a stranger.** It is a great tool and it is for people who
  already know the user's voice.

## The collab pitch

Four lines, in this order: what you have watched them do, the specific idea,
what they get, what you need from them. On Facebook there is no duet/stitch
mechanic to pitch, so pitch the concrete format instead: who posts first, a
shared Reel cross-posted to Instagram, a guest appearance on a Live, a track
feature — name the asset and who does what. A shared post that lands on both
audiences is the strongest single growth mechanic on Facebook that does not
involve paying anybody. Pitch it as that and be concrete about who does what.

## Follow-ups

Two. That is the number.

- **+4 days** - add something new. Never "just bumping this". If there is
  nothing new, there is no follow-up.
- **+10 days** - the close-the-loop message. Say you will stop, and mean it.
  This one gets a surprising share of the total replies, because it removes
  the pressure.

Then stop. A third converts nobody and costs the relationship.

**Follow-ups only apply inside the messaging window.** After 24 hours from
the person's last action, a Page may only send non-promotional tagged
messages, and manual replies under the Human Agent tag run to 7 days. Do not
plan a +4 or +10 day follow-up against a conversation that has gone quiet
past the window — if they have not written back, the follow-up cannot go out
as a normal message, and planning it anyway is planning to break the rule.
Follow-ups are for live conversations, not for chasing silence.

## Never

- Never automate outreach DMs, and never use a tool that sends on a schedule to
  people who did not interact. It violates Facebook's terms and restricts the
  Page. There is no CLI that sends DMs at all — and that is a feature, not a
  gap to work around.
- Never fabricate having watched something, a mutual, or a shared anything.
- Never open with "Hey! Quick question" and then not ask a question.
- Never send the pitch in the same message as the compliment.
- Never try to cold-DM someone Facebook does not let the Page message. A
  message that cannot be delivered is not outreach, it is wasted effort — and
  repeated attempts look like spam. Remember the Page can only message
  someone who has already interacted with it, and only inside the window.

## Output

The message, the character count, and the two follow-ups with the day each
goes out, all run through `/fb-humanizer` and read against
`~/.claude/facebook/voice.md` if it exists. There is no brand-voice file yet
— Syed wants the voice natural and human, not computerized, and the draft of
that file is still open. Until it exists, write plain and human and do not
invent a voice file. **Syed sends every one of these by hand** in Messenger
or Business Suite — this skill drafts only.

## Sources

Facts above are grounded in the Facebook Research Brief
(`~/workspace/custom-skills/fb-research/FACEBOOK-RESEARCH-BRIEF.md`,
researched 1 Dec 2026), §3 (the 2-link cap), §5 (Pages vs profiles), §10
(private replies), §11 (DMs / Messenger: 24-hour window, Private Replies,
auto-replies, comment-to-DM, what is not possible natively) and §17 (tool
reality — no Messenger/DM commands), and in the facebook-cli connector doc
(`/opt/hatch/connectors/facebook_cli/CONNECTOR.md`). Key sources: Meta
Messenger Platform policy / Private Replies, via InstantDM, "Facebook DM
Automation", Aug 2026; NapoleonCat, "Facebook Automated Responses | Complete
2026 Guide", Nov 2026, and "Facebook Messenger Auto Reply", Nov 2026;
Omnichat, "Facebook Auto Reply for Business", Nov 2026; TAAM Marketing,
Nov 2026 (comment-to-DM as a link workaround); Meta Business Help Center
comparison table (Pages vs profiles), via Dev.to, 27 Oct 2026.
