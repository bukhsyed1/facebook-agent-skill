---
name: fb-humanizer
description: >-
  Strip the machine fingerprint out of any draft - em dashes, AI slop words,
  invisible watermark characters - and score it against a five-check detection
  panel before it goes out. Use whenever text needs to sound human, when the
  user says humanize, "does this sound like AI", "remove the em dashes",
  "de-slop this", "this sounds like ChatGPT", or before any caption, script,
  comment, reply or DM is shown to the user.
---

# fb-humanizer

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026).
Where the brief lists a conflict or an unverified claim, this skill says so
rather than picking a side silently.*

**Standing rule: draft for approval only.** This skill cleans and scores
text. It never posts, publishes, schedules, or messages anything. Nothing
goes out without Syed's explicit approval each time.

Two tools live in this folder and they both actually run. Use them. Do not
eyeball this.

```bash
python3 humanize.py draft.txt --report        # clean it, show what changed
python3 detect.py draft.txt                    # score it, five checks
python3 detect.py before.txt after.txt         # prove the delta
```

Both read `slop.json`: 175 stock words and phrases with plain-English
replacements, 18 invisible character classes, 11 typographic substitutions
and 17 structural tells. The last block of each list is Facebook-specific,
the vocabulary that only shows up in Facebook Page posts, Reel captions and
voiceovers — including engagement-bait phrasing that is also a policy risk
on Facebook. It is meant to be edited. If the user has a word they always
use that the lexicon strips, take it out of the file.

**Voice:** no `~/.claude/facebook/voice.md` exists yet — do not invent one.
Syed wants the voice natural/human, not computerized; the draft is still
open. If it exists, read it; until then, write in plain spoken language and
let Syed correct it.

## Why this matters more on Facebook than it looks

Captions are short and scripts get said out loud. A written-sounding line
in a caption — where only ~125 characters show on mobile before "See more"
(~477 on desktop; both figures are from counter sites, device-dependent,
and Meta publishes no official fold figure, brief §9) — is a larger share
of the text than the same line in an essay, and a voiceover that nobody
could say naturally is obvious in the first take. The tell here is not a
detector flagging the post. The tell is a person scrolling past something
that reads like a brand, or a creator stumbling over their own script.

One Facebook-specific length warning: the CLI caps a Page post at 1,024
characters (brief §17) against Facebook's own ~63,206-character post limit
(a guides' figure — Meta publishes no maximum, brief §9, Conflicts item
12). A cleaned draft longer than 1,024 characters cannot go out through
the CLI; shorten it, split it, or post it by hand. The Reels caption limit
via the publishing API is 2,200 characters.

## What gets fixed automatically

**1. Invisible characters.** Zero-width spaces and joiners, word joiners,
soft hyphens, byte-order marks, Unicode tag characters, invisible
separators, non-breaking and narrow spaces. A keyboard does not produce
these. They survive copy-paste, they are invisible in every editor, and
they are the most mechanical thing in generated text. `humanize.py`
deletes every one, including any remaining Unicode format character it does
not have a name for.

**2. Typography.** Em dash to comma, en dash to hyphen, curly quotes to
straight, ellipsis to three dots, bullet character to hyphen. The em dash
pass is the one that matters: it collapses the dash to a comma and then
cleans up the double punctuation and orphaned periods that leaves behind.

**3. The slop lexicon.** delve, leverage, robust, seamless, crucial,
testament to, "in today's fast-paced world", plus the Facebook block:
"stop scrolling", "in today's post", "follow for more", "tag someone who
needs this", "the algorithm loves" (→ "Facebook pushes"), "run don't
walk", "you NEED this", "follow for part 2". Each swapped for a plain word
or deleted, with capitalisation preserved and URLs left untouched.

**The Facebook block is also a policy block — read this before deleting
entries from it.** Three kinds of phrasing in it are slop *and* a policy
risk, grounded in the brief:

- **"comment LINK" / "type LINK in the comments" / "link in first
  comment" / "link in the comments".** The "link in first comment"
  workaround is dead for capped Pages: Meta's Help Center article on links
  in organic Page posts counts links in comments toward the 2-per-month
  cap, and the cap "may not apply to all Pages" — so do not tell a user
  their Page is capped (or not) without checking the Page itself (brief
  §3, Conflicts items 4–5). "Link in bio" does not work the same way on
  Facebook either: a Page's link lives in its intro, its action button, or
  the post itself — and a post with a link is a link post, with the reach
  cost that carries (98.9% of US Facebook post views in Q2 2026 had zero
  external links, brief §3). The legitimate free route around the cap is a
  Business Suite comment-to-DM trigger, not a bait comment.
- **"share to enter" / "like and share to win" / "tag a friend to
  enter" / "tag 3 friends to enter".** Facebook does not allow a Page
  giveaway or contest that makes people share the post, tag friends, or
  post on a personal profile to enter; entering by liking or commenting is
  the allowed route (brief §3). That phrasing is a policy violation
  waiting to happen, not just an ugly line.
- **"smash that like button" / "hit like if" / "comment yes if you
  agree".** Engagement bait. Meta keeps engagement bait out of
  recommendations under the Recommendation Guidelines and gives it reduced
  distribution in Feed under the Content Distribution Guidelines
  (brief §1).

## What does NOT get fixed automatically

Structural tells get **flagged, not rewritten**, because changing the shape
of a sentence needs judgement:

- "It's not just X, it's Y" and "not only X but also Y"
- Rule-of-three triads
- Rhetorical one-word question lines: "The result?"
- The video preamble: "in this video I'm going to show you" / "in today's
  post"
- Emoji bullet lists
- Three or more shouted words in a row
- Hashtag walls — Facebook publishes no hashtag cap; the only
  quasi-official figure is Meta's Facebook for Creators FAQ, "no more than
  5 hashtags performs best" (brief §8, Conflicts item 21). A wall is
  spam-looking, not unpostable — which is worse, because nothing stops you
  posting it.
- Reflex bait: "follow for more", "tag someone who", "comment LINK",
  "share to enter"
- Link bait: "link in bio", "link in first comment", "comment LINK" — see
  the policy note above

That list is your job. Rewrite each flagged line by hand, keeping the
meaning, then re-run `detect.py`. This is the part that moves the score
from REVIEW to PASS, and it is the part a script cannot do.

## The five checks

`detect.py` scores five signals 0-100, higher is more human:

| check | what it measures | machine looks like |
| --- | --- | --- |
| BURSTINESS | sentence-length variation | every sentence the same length |
| SPECIFICITY | numbers, names, concrete markers per 100 words | abstract nouns, no figures |
| SLOP DENSITY | lexicon hits per 100 words | stock vocabulary |
| FINGERPRINT | invisible chars, em dashes, curly quotes per 1k chars | typographically perfect |
| VOICE | contractions, person, structural tells | no contractions, staged reveals |

The verdict weights the mean at 60% and the **weakest single check** at 40%,
because one signal is enough. PASS needs an overall of 70+ with no check
below 55.

## Say this honestly

These are five local heuristics modelled on the signals public detectors key
on. They run entirely on the user's machine and nothing is uploaded. They are
**not** GPTZero, Originality, Copyleaks, Winston or Turnitin, they do not call
those APIs, and they cannot promise those verdicts. Fixing what they measure
does tend to move those numbers, because they are measuring the same underlying
things. That is the claim. Do not make a bigger one on the user's behalf, and
do not tell a user their text is undetectable.

## Order of operations

1. `humanize.py draft.txt -o clean.txt --report`
2. Read the structural flags. Rewrite those lines yourself.
3. `detect.py draft.txt clean.txt` to show the before and after.
4. If the verdict is not PASS, fix the weakest check named in the output and go
   again. Two rounds is normal. Five means the draft was written by formula,
   and the fix is a different draft, not more passes.
5. Show the user the cleaned text and the score. Never the score alone.
