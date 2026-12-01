---
name: fb-profile
description: >-
  Score a Facebook Page out of 100 against a 12-part rubric and rewrite the
  parts that lose points - Page name, intro/bio, pinned post, Highlights /
  Featured, link handling under the 2-link cap, feed legibility, photos, CTA
  button, verification, recent activity. Use when the user says "optimize my
  Facebook Page", "fix my Page bio", "score my Page", "why don't people follow
  me", or pastes their Page and asks how it reads.
---

# fb-profile

*Adapted from Jake Schincariol's Instagram Agent Skill pack (MIT license),
re-grounded for Facebook from the Facebook research brief
(`../fb-research/FACEBOOK-RESEARCH-BRIEF.md`, researched 1 Dec 2026). Where
the brief lists a conflict or an unverified claim, this skill says so rather
than picking a side silently.*

Almost everybody optimises the wrong thing here. The Page is not a
storefront people browse. It is a **decision screen**, arrived at from one
Reel or one shared post, and it gets about three seconds to answer one
question: is there more of that here, and is it for me.

Facebook facts that shape everything below (all grounded in the brief):

- **The Page name is the clean brand name — nothing appended.** Meta's
  Page-name rules forbid descriptions or slogans in the name: the name
  must accurately reflect the Page and be simple, specific and
  grammatically correct; no abusive terms; no "official" unless it is the
  official Page; no all-caps except acronyms; no symbols such as the
  registered mark, no unnecessary punctuation; no variation of "Facebook",
  "Meta" or other Meta product names; cannot be only a single general word
  (e.g. "Pizza") or only a general place name. Meta's own example of a
  banned name is *"The Best Cafe – We serve the best coffee in town"* —
  the description belongs in About, not the name. A `Name | Genre`
  suffix is the same construction (brand + description after a separator,
  and `|` is unnecessary punctuation), so do NOT recommend it: it risks
  rejection at Meta's name-change review, and if approved it is hard to
  undo. The genre words go in the Intro, About, categories (up to three)
  and post copy instead — Facebook and Google search read those fields
  too, and no controlled test was found showing keywords in the name
  improve discovery, reach or follows. **Correction (1 Dec 2026):** v1.0
  of this skill recommended the pipe format; deep research the same day
  proved that advice unsound (see the brief's Dec 1 addendum). A Page
  that changes its name is widely reported to be locked out of further
  name changes for 60 days — **unverified as a Meta rule**: no Meta Help
  page states a period, though the 60-day figure also appears in
  Facebook's in-product Edit screen, so treat it as a working assumption.
  Meta publishes no character limit for Page names (guides quote 75
  characters, but that figure could not be matched to any Meta source).
  The @username is at least 5 characters, letters A–Z, numbers 0–9 and
  periods only; no generic terms or domain extensions; only a Page admin
  can create or change it. Meta states no maximum length; two guides
  agree on 50.
  **Sourcing caveat:** Meta's Help Center pages returned HTTP 403 on
  1 Dec 2026 and rendered blank signed-out, so the rule text above is
  via multiple independent guides quoting Meta verbatim and in agreement
  — do not present it as read directly from Meta.
- **The intro / bio is a conflict, not a number.** The profile bio (Intro)
  is widely reported at 101 characters; the Page bio / short description
  is reported at 255 characters in the setup flow, and Meta's Graph API
  Page reference gives the Page Description field as 100 characters.
  Meta's Help Center gives no character count for either. Plan the intro
  to fit the shortest credible figure (100 characters) and verify in the
  app — do not teach 255 as settled.
- **Pinned posts are a conflict: 1 vs 3 vs 5 vs 6.** The classic rule,
  most consistently reported, is one pinned post at a time — pinning a
  second automatically unpins the first ("Pin to top of Page" / "Pin post"
  in the three-dot menu; admin or editor only). Some 2026 guides now
  report up to 5 (or 3, or 6 in a Featured carousel) pinned/featured
  items. No official Meta page stating a current number was found. The
  multi-item figures likely describe the newer Featured section. Verify
  in-app before teaching a number.
- **Highlights DO exist on Facebook — for profiles.** Facebook's Help
  Center documents Story Highlights for personal profiles: Highlights
  keep stories on the profile after the usual 24 hours, until removed,
  built from the Story archive. **Whether Pages can create Highlights is
  unverified**: one guide says "Pages can create and manage Highlights in
  Meta Business Suite"; no Meta page confirming Page Highlights was found.
  The row of photos/stories near the top of a profile is what Meta calls
  the **Featured** section; story Highlights live inside it as Featured
  collections, and Pages pin posts with "Pin to Featured," placing them in
  a Featured section above the timeline. Score Featured/Highlights on what
  the Page actually shows, and verify in Business Suite before claiming a
  Page has Highlights.
- **The link rule that changes everything: 2 links a month.** Meta's Help
  Center article "About links in organic Facebook Page posts and comments"
  states affected Pages can "include links in up to 2 organic posts or
  comments per month" without a subscription; the free allowance resets on
  the 1st of each month. Links in the post body **and** links in comments
  count toward the 2 — the "link in first comment" workaround is dead for
  capped Pages. One post with three links still uses only one of the two.
  Exemptions Meta lists: extra links in the comments of a post that
  already has a link; links to Meta's own apps; links from Facebook's
  affiliate partnerships; links in ads. The Page's website in its intro,
  its action button and its Stories are not posts and are reported
  unaffected. The cap "may not apply to all Pages" — rollout is in waves,
  some Pages are capped and some are not. Do not tell the user their Page
  is capped (or not) without checking the Page itself. Meta One tiers:
  Essential $14.99/mo = still 2; Advanced $49.99 = 8; Expert $149.99 = 20;
  Max $499.99 = unlimited. The wider context: 98.9% of US Facebook post
  views in Q2 2026 had zero external links (Meta Widely Viewed Content
  Report).
- **One pinned comment per post, Page-admin only** (unlike TikTok, where
  feed-video pinning is unreliable): hover the comment → three dots →
  "Pin comment" (desktop); press-and-hold → "Pin comment" (mobile).
  Pinning another replaces it. Hiding a comment makes it invisible to
  everyone except the writer and their friends; deleting removes it
  permanently. There is no Page-wide "hold every new comment until an
  admin approves it" switch — control is via keyword Page Moderation, the
  profanity filter, Moderation Assist and comment ranking, reviewed after
  the fact in Comments Manager.
- **Profile photo:** shows as 176x176 px on computers, 196x196 on phones;
  cropped to a circle — keep logo/face centred. Recommended upload:
  320x320 px minimum, 1:1 (400x400 recommended).
- **Cover photo:** shows as 851x315 px on computers, 640x360 px on
  phones; upload at least 400x150 px. Keep text/logos centred so nothing
  is cropped on mobile; avoid text in corners. Cover videos: 20–90
  seconds, ideally 1080p.
- **Call-to-action (action) button:** below the cover photo; options
  include Learn More, Shop Now, Contact Us, Book Now, Visit Group, Call
  Now, Send Message, Send WhatsApp Message. It is the Page's primary
  conversion control — and it is not a post, so the 2-link cap does not
  touch it.
- **Verification in 2026 — two routes.** Legacy blue badge (free,
  notability-based): authentic, unique, complete and notable; requires a
  complete profile, at least 1 recent post, 30+ days active, two-factor
  authentication, and following Community Standards. Meta Verified / Meta
  One (paid subscription, launched 15 Sep 2026): verified badge plus
  proactive impersonation monitoring and priority support; Standard /
  Essential $14.99/mo, Plus / Advanced $49.99, Premium / Expert $149.99,
  Max $499.99 per Page. The July 2026 free selfie verification badge is
  for personal profiles only — Pages are not eligible.
- **Page Stories are photo-only through the CLI, with no scheduling.**
  `pages stories create` takes text up to 1,024 characters, one PNG or
  JPEG photo, or both. Video is not supported, there is no scheduling
  parameter, and a published Story cannot be edited. Stories last 24
  hours; Page Story metrics stay viewable in Insights for 28 days. In
  Business Suite, Stories can be scheduled for a Page — personal-profile
  Stories cannot.
- **Scheduling:** Business Suite schedules Page posts 20 minutes to 29
  days ahead; the CLI route is 10 minutes to 29 days (near-end conflict,
  brief §7). Editing a scheduled post is conflicted too: mobile help says
  delete and recreate; the desktop Planner offers Edit/Reschedule.
- **Complete the Page:** Meta's setup flow asks for name, category (up to
  three), short description, contact details, website/social links, hours,
  profile + cover photos, CTA button. Guides uniformly advise completing
  every field; no Meta statement was found quantifying a completeness
  effect on search or verification.

## Tool reality

Facebook **does** have a working CLI in this workspace
(`/opt/hatch/bin/facebook-cli` — see
`/opt/hatch/connectors/facebook_cli/CONNECTOR.md`). What it can do for
this skill: `pages list` (Pages the user manages) and `pages info` read a
Page's details — name, intro, photos, CTA, follower counts — so the
public-facing parts of the score can be checked from the CLI instead of
from a screenshot. `pages posts list` / `pages posts get` read the Page's
own posts with views and engagement for the recent-activity item.
`pages account-insights` reads follower growth, views, engagement and
audience data.

What it cannot do: **no Page profile management** — it cannot change the
Page name, bio/intro, profile photo, cover photo, CTA button, category or
verification status. It cannot pin a post or a comment, edit a published
post or comment, post video to Stories, or schedule a Story. Every one of
those fixes is manual by the user in the app or Meta Business Suite.
**This skill drafts for approval only and never posts or edits anything.**
It scores and rewrites; the user applies each change themselves.

## Input

Ask the user to paste or screenshot: the Page name, the @username, the
intro, the About info (category, contact, website, hours), the CTA button,
what is pinned / in Featured, the Highlight or Featured-collection names
if any, the profile and cover photos, verification status, and the first
nine posts/Reel covers. A screenshot of the top of the Page plus the first
two feed rows is enough for a first pass. Or read the public-facing fields
with `pages info` for the Nebula Audio Page (ID 1078739355327299), the
Vexa Vertex Page and the Talia Ash Page.

Do not log into Facebook on their behalf. This skill never posts or edits
anything — it drafts rewrites for the user to apply themselves.

## Score it

Read `rubric.json` in this folder. Twelve items, 100 points, each with
what full marks looks like, how it usually fails, and whether it is
verifiable from outside the Page or only in the app / Business Suite.
Score every item, show the table, give the total. Be honest. Most Pages
land in the 30s and 40s on the first pass and a generous score is useless.

```
PAGE SCORE  38/100

  page name        2/12   slogan stuffed into the name
  intro first line 3/12   three nouns and a line that reads like a slogan
  pinned post      0/12   nothing pinned
  highlights       0/8    no Featured collections; Stories expire unseen
  link handling    2/8    a link in every caption, cap nearly spent
  feed legibility  4/10   six of nine covers are a face mid-sentence
  ...
```

## Then rewrite, in this order

Fix in descending order of points lost. Do not rewrite everything at once,
the user has to actually go and change each of these.

**1. The Page name — keep the clean brand name, do not change it.**
The bold line under the photo, not the @username. Full marks is the
official brand name exactly as the user is known everywhere else
("Nebula Audio"), with nothing appended — no genre, no descriptor, no
slogan, no pipe. Meta's rules forbid descriptions or slogans in the name
(Meta's own banned example: "The Best Cafe – We serve the best coffee
in town", which belongs in About), and a `Name | Genre` suffix is the
same construction, so never recommend it: it risks rejection at Meta's
name-change review, and if it is approved the user is stuck with it.
Do not offer keyword-suffixed name options. The fix for "the name says
nothing about what this Page does" is the Intro rewrite in item 2, not
a rename — put the genre words there, in About, in the categories (up
to three) and in post copy, where Facebook and Google search also read
them. If the Page's current name is already the clean brand name, say
so and give it full marks; if it is a slogan or has a descriptor
stuffed into it, the fix is to strip it back to the brand name only —
and warn the user first that a name change is a big step: a name change
is widely reported to lock further changes for 60 days (unverified as
a Meta rule, but shown in Facebook's in-product Edit screen, so treat
it as a working assumption), and Meta reviews every request. Say
plainly that the 75-character figure is guide-reported, not
Meta-published. The @username (min 5 characters, letters/numbers/
periods) should be readable, sayable out loud, and the same handle as
the other platforms.

**2. Intro line one, inside the shortest credible limit.** Who this is for
and what changes. Not a job title, not adjectives, not a pipe-separated
list of identities. Plan to **100 characters** (the Graph API Page
Description figure) and verify in the app — the 255-character setup-flow
figure conflicts with it, so do not write a 200-character intro and call
it safe. Give the rewrite counted, and show the count. The genre words
the name must not carry go here instead: e.g. "Independent dark fantasy
rock label — Vexa Vertex & Talia Ash." Then the rest of
the intro plus the About fields (category up to three, contact, website,
hours) carry one piece of proof or one specific offer, in sentences
rather than a list.

**3. The pinned post.** One slot under the classic rule, three different
jobs it could do: the best proof, the clearest explanation of the offer,
the best introduction to the artist. This is the highest-leverage fix on
the whole Page and it takes a few taps. **State the conflict honestly:**
guides report 1, 3, 5 or 6 pinned/featured items and no official Meta
page states a current number — score what the Page actually shows, pin
the single best post first, and check in the app whether a Featured
carousel holds more before promising more slots. Only the Page's own posts
can be pinned, admin or editor only.

**4. Highlights / Featured.** Two to four named collections built from
the Story archive, named for the questions a listener asks: New single,
Live, Behind the songs, About. Not "Random". Each needs a cover image and
a name. **State the verification gap:** Highlights are documented for
personal profiles, not for Pages — one guide says Pages can manage them
in Business Suite, no Meta page confirms it. If the Page shows no
Featured row, say so and tell the user to check Business Suite; do not
score a feature the Page may not have as if it does. If the user has no
Stories in the archive, the fix is to start posting Stories (photo
Stories can go out via the CLI; video Stories are app/Business Suite
only), not to fake Highlights. Stories expire after 24 hours unless saved
here, so Highlights are the Page's permanent shelf — the pinned post is
the welcome mat, Highlights are the filing cabinet.

**5. Link handling under the 2-link cap.** The Page gets 2 links a month
in organic posts or comments if the cap has reached it — and the cap may
not have reached this Page, so check first. Either way, the rewrite is
the same: stop putting a link in every caption. The intro website and the
CTA button are not posts and are reported unaffected, so the link lives
there permanently; each month's 2 links are spent deliberately on the
thing that matters most (the new single, the album), one per post at most.
The free workaround is comment-to-DM in Business Suite: ask people to
comment a word and Facebook automatically sends them a DM with the link.
Never teach "link in first comment" as a dodge — comments count toward
the cap. If the user is spending links on every post, say so — that is
the fastest way to burn the month's allowance and the reach that goes
with it.

**6. Feed / grid covers.** The first nine posts at thumbnail size. Reel
covers get chosen at upload (from a video frame, or an uploaded 9:16
image) — **not** left as whatever frame one was — and changing a cover
after posting is unverified (no Meta page describes it; guides do not
agree), so a bad cover is effectively permanent; get it right before
posting. A cover with three or four words of text makes a feed readable
in one glance, and a stranger should be able to name the niche without
tapping anything. Keep text centred: the cover shows 851x315 on desktop
and 640x360 on phones, and text in the corners gets cropped on mobile.

**7. Profile and cover photos.** Profile photo: face or logo fills the
circle that renders 176x176 on desktop and 196x196 on phones; keep it
centred (circle crop), shot clean, background not competing; upload at
least 320x320. Cover photo: 851x315 desktop / 640x360 phones, text and
logos centred, nothing important in the corners. A cover video (20–90
seconds, ideally 1080p) is an option for a Page that has one.

**8. CTA button.** One button, below the cover photo, matching what the
intro just promised: Send Message for a label that answers DMs, Shop Now
for merch, Learn More for the new single. A button that points nowhere
useful is a lost conversion — and unlike a post link, it never spends
the 2-link allowance.

**9. Verification.** If the Page is not verified, say which route fits:
legacy blue badge (free, notability-based — needs a complete Page, a
recent post, 30+ days active, two-factor authentication) or Meta Verified
/ Meta One (paid, from $14.99/mo per Page, badge plus impersonation
monitoring and priority support). Do not promise the legacy badge — it is
notability-based and Facebook decides. And do not send the user after the
July 2026 free selfie verification: it is personal profiles only, Pages
are not eligible.

**10. Recent activity.** Posted in the last few days and replied to
comments on the most recent post — including pinning the best comment
(one pinned comment per post, Page-admin only). A two-week gap reads as
an abandoned Page. Note: Meta publishes no daily post limit and enforces
behaviour-based throttles instead, so activity matters because a live
Page converts visitors, not because posting volume buys ranking.

## Output

Score table, then the rewrites as copy-ready blocks in fix-first order,
each run through `/fb-humanizer`. Re-score at the end and show the delta
honestly. If the rewrite reaches 84 and not 98, say 84, and say what the
rest needs, which is usually a feed, a posting habit and a pinned post
that does not exist yet. None of that is a rewrite.

Nothing is saved to Facebook by this skill. The user edits each field in
the app or Business Suite — the CLI cannot change Page name, bio, photos,
CTA button or verification. If the user wants to check what is actually
performing, point them at Business Suite Insights (manual, in the app /
on the web) or `pages account-insights` / `pages posts list` for their own
Page's numbers — this skill does not pull analytics itself.
