# Proven formulas (viral posts the user found; read before every hot topic post)

Copy the FORMAT and the hook psychology only. Never copy their text, never use game logos, characters, key art,
screenshots or AI images of the game, and never invent facts: everything still needs 2 agreeing sources.

## 1. Dense one-screen "hidden controls" grid (sector7gaming.official, 30 Nov 2026)
64.3K likes, 38.7K shares, 1,807 reposts, 218 comments. A Reel with music showing one tall infographic.
- Hook in huge slanted caps: "GTA 6 HAS 14 HIDDEN CONTROLS" + smaller line "YOU PROBABLY DIDN'T KNOW EXISTED".
- 14 numbered rows in 2 columns, each: number, small picture, title, one-line how-to, BUTTON ICONS on the right (L1 + D-pad, double-tap Triangle x2).
- A gold "BONUS" row at the bottom, then a "Follow @... for more" bar.
- Why it works: everything visible at once (people pause, screenshot, save), the "you didn't know" curiosity hook, and a big number.
How we do it: newsbot/make_checklist_reel.py with "hook_style": "slant", "hook_sub", "buttons" per item, "bonus" (10 to 14 items).

## 2. "Permanent unlocks you should do" carousel (gta6.intel_, Dec 2026)
50.6K likes, 37.5K shares, 1,239 reposts, 434 comments. Carousel, one item per slide.
- Caption hook: "Here are 8 permanent unlocks in GTA 6 that you should do!"
- Each slide: big picture on top, purple panel: "08 / 08 • MAX FOCUS" (kicker = the reward), huge title ("THE IGUANA SHOOTING BET"), 2-3 lines with the exact place, what to do and the payoff ("$250 bet", "unlock max focus").
- Why it works: stakes (permanent reward), concrete place + action + payoff, swiping.
How we do it: newsbot/make_carousel.py (17:50 slot).

## Patterns to reuse
- A number in the hook (8, 10, 14). Bigger lists get saved more, as long as each item is real.
- Words that trigger curiosity or fear of missing out: "hidden", "you didn't know", "permanent", "before it's too late", "missable".
- Each item = exact action + exact payoff. No vague tips.
- End with a save/follow call to action.
- Use the hottest game (GTA 6 now) most of the time, but rotate topics so the same list isn't posted twice in 7 days.
