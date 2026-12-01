# Facebook Agent Skill

Thirteen skills that run a Facebook Page the way a good operator would — writing, planning, scoring, replying, and auditing — built on deep research into how Facebook actually works in late 2026, not on Instagram habits carried over.

This is a Facebook adaptation of [Jake Schincariol's Instagram Agent Skill pack](https://github.com/Jakeschincariol/instagram-agent-skill) (MIT). The 13 skills keep the original pack's structure and quality bar, but every rubric, limit, and recommendation was re-grounded in Facebook sources. The skills cross-reference each other (for example `fb-viral` imports from `fb-reel`), so they ship as one repo, exactly like the original pack.

## The 13 skills

| Skill | What it does |
|---|---|
| `fb-reel` | Write a Facebook Reel from a raw idea: hook options off 26 formulas, the spoken script, the on-screen text, and a timed beat sheet — scored before you shoot. |
| `fb-viral` | Find the Facebook Reels actually working in your niche, rank them by how far each beat its own Page, name the hook formula each used, and build a swipe file. |
| `fb-profile` | Score a Facebook Page out of 100 on a 12-part rubric and rewrite the parts that lose points. |
| `fb-plan` | Build the week on Facebook: what to post, which format, when, and who to engage with. |
| `fb-caption` | Write the Facebook caption — the line that survives the "See more" cut, the body, the single ask, search terms, and one to three hashtags (no hard cap on Facebook) — linted before it goes out. |
| `fb-carousel` | Build a Facebook multi-photo post: the cover that earns the swipe, slide-by-slide copy, and the 1080×1080 files to upload. |
| `fb-story` | Write the day's Facebook Stories: the frame-by-frame sequence, which stickers to use where, and the one that moves people into the DMs. |
| `fb-comment` | Write comments on other people's Facebook posts and Reels that read as a person with an opinion, not a bot. |
| `fb-reply` | Handle the comments under your own Page posts and Reels: draft replies sorted by which ones are worth answering. |
| `fb-dm` | Write Facebook Messenger DMs that get replies: the keyword delivery, the first message to someone who engaged, the collab pitch, and the two follow-ups. |
| `fb-repurpose` | Turn one long asset — a YouTube video, podcast, livestream, newsletter, or blog post — into a week of Facebook posts. |
| `fb-audit` | Post-mortem on what you've already posted: which Facebook posts worked, why, and what to stop making. |
| `fb-humanizer` | Strip the machine fingerprint out of any draft — em dashes, AI slop words, invisible watermark characters — and score it against a five-check detection panel. |

## The one rule

**These skills write and draft for approval only. They never post, publish, schedule, comment, or DM anything by themselves.** Everything they produce is shown to the user first.

## Research grounding

The conversion started from research, not from find-replacing "Instagram" with "Facebook". The full brief — 18 topics, ~86 sources including 18 official Meta docs, and a 22-item conflicts section where sources disagree — is in [`fb-research/FACEBOOK-RESEARCH-BRIEF.md`](fb-research/FACEBOOK-RESEARCH-BRIEF.md).

Findings that changed the build:

- **Meta One 2-link-per-month cap.** Affected Pages can include links in up to 2 organic posts or comments per month without a subscription. Links in the post body **and** links in comments both count, so the old "link in first comment" workaround is dead for capped Pages. The cap "may not apply to all Pages" — Meta is rolling it out in waves, and whether it applies to a given Page (including the Nebula Audio Page) has to be checked on the Page itself, not assumed.
- **March 2026 originality update.** Meta now prioritizes original content in Feed and Reels and deprioritizes unoriginal content — re-uploads and low-value edits of someone else's post. Pages that keep posting primarily unoriginal content can be deemed non-recommendable and demonetized. This is the single most important 2026 rule for a Page.
- **Highlights DO exist on Facebook profiles.** The "no Highlights on Facebook" claim was wrong; Meta's own Help Center documents Story Highlights. Page Highlights are a different story — no Meta page confirming them was found, and `fb-profile` says so.
- **Every video on Facebook is now a Reel.** Since June 2025 there is no separate feed-video format. The Reels Publishing API still caps at 3–90 seconds and 30 Reels per 24 hours.
- **Comment-to-DM is the free workaround for the 2-link cap.** Ask people to comment a word and Business Suite automatically DMs them the link — no post link spent.

Where sources still conflict (for example the scheduling window, 10 minutes to 30 days vs 75 days; the multi-photo maximum), the skills state the conflict rather than silently picking a side.

## Use

Copy any `fb-*` folder into your agent's skills directory. Each skill is self-contained except for the cross-references noted inside it (notably `fb-viral` → `fb-reel`). The scripts (`hookscore.py`, `beats.py`, `swipe.py`, `caption.py`, `detect.py`, `humanize.py`) are text-only and local — no uploads, no network calls, no posting. Tool reality is documented in the brief (§17): what an agent can actually do on Facebook comes from the `facebook-cli` connector, and the skills only reference tools that exist.

## Credit and licence

- Original Instagram Agent Skill pack by [Jake Schincariol](https://github.com/Jakeschincariol/instagram-agent-skill), MIT licence.
- Facebook adaptation by Syed Bukhari ([bukhsyed1](https://github.com/bukhsyed1)), December 2026. Same MIT terms — see [LICENSE](LICENSE).

## Version history

- **v1.1.0** (1 Dec 2026) — fb-profile Page-name fix: full marks is now a clean brand name, not a "Name | Genre" suffix. The pipe format risks rejection under Meta's no-descriptions-in-the-name rule, so genre words go in the Intro, About, categories and post copy instead. Rubric points unchanged (name still 12, total 100).
- **v1.0.0** (1 Dec 2026) — initial release.
