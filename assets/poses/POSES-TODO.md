# Exercise poses to generate

**Priority (15 Nov 2026):** exercise poses 6, 7, 4, 13, 8, 10 first — the best-performing posts in the niche are cheat sheets with the mascot doing each exercise. Also a set of 'muscle highlight' busts (front and back, standing, arms by the sides) with one muscle tinted cyan: chest, upper back, lats, side delts, biceps, triceps, forearms, quads, hamstrings, calves, abs.

Save each as a transparent PNG (a JPG with a baked-in checkerboard is fine: `python3 -I tools/cutout.py in.jpg assets/poses/name.png` removes it) in `assets/poses/` with the file name below. Portrait, roughly 700×1240 px like the existing poses.

## Style block (paste before every prompt, and attach crossed.png as the character reference)

Same character as the reference image: muscular man with fully red skin and a red full-face mask, glowing cyan
eyes, cyan wristbands, black athletic shorts with a small side slit, black sneakers with red soles. Clean cartoon
illustration, bold black outlines, cel shading, same proportions and line weight as the reference. Full body and
all equipment visible, nothing cropped. Transparent background, no floor, no shadow box, no text, no logo.
Equipment in black and dark grey only.

## Muscle highlight busts (17 Dec, from sheet)
✅ muscle-chest, muscle-traps (back), muscle-lats (back), muscle-side-delts, muscle-biceps, muscle-forearms, muscle-quads, muscle-calves (back), muscle-abs. Small (~130×355): use at most ~500 px tall.
Still missing: **muscle-triceps** (back view; the sheet's front-view triceps bust had no visible tint) and **muscle-hamstrings** (back view).

Sheets: several poses on one transparent PNG can be split with `python3 -I tools/split_sheet.py sheet.png assets/poses name1 name2 …` (row by row, left to right; "-" skips one).

## Push

1. ✅ **incline-press.png** — Incline dumbbell press. Lying on a black adjustable bench set at about 30°, three-quarter
   side view from his left. Bottom of the rep: dumbbells just beside the upper chest, elbows slightly below the bench,
   forearms vertical, feet flat on the floor.
2. ✅ **bench-press.png** (17 Nov; bar sits a bit high, over the upper chest) — Barbell bench press. Lying on a flat bench, side view. Bar lowered to mid-chest, hands a bit
   wider than shoulders, plates on both ends, feet planted. No rack uprights in front of his face.
3. ✅ **shoulder-press.png** (17 Dec, hi-res single) — Seated dumbbell shoulder press. Sitting upright on a bench with a vertical back pad, front
   three-quarter view. Arms fully extended overhead, dumbbells above the shoulders, slightly in front of the head.
4. ✅ **lateral-raise.png** (17 Dec, from sheet) — Dumbbell lateral raise. Standing, front view. Arms raised out to the sides to shoulder height,
   elbows slightly bent, dumbbells level with the shoulders, torso straight. Arms almost straight, forming a T with the body;
   dumbbells out at the sides, NOT above the head (17 Nov attempt came out as a press → saved as shoulder-press-standing.png).
   Extra: ✅ **seated-press.png** (17 Dec) — seated on a high-incline bench (~60°), dumbbells at shoulder height, elbows at 90° (bottom of a seated shoulder press / high-incline press). Wide pose (566×637), size it by width.
   Extra: ✅ **incline-press-2.png**, **bench-press-2.png** (17 Dec, from sheet, small) and **shoulder-press-standing-2.png** (17 Dec, hi-res) — alternative versions.
   Extra: ✅ **bench-press-top.png** (17 Dec, hi-res) — barbell bench press, top of the rep, arms extended. Wide pose (540×482): size it by width.
   Extra: ✅ **shoulder-press-standing.png** (17 Nov) — standing dumbbell press, elbows at 90°, dumbbells at head height.
5. ✅ **dips.png** (17 Dec, hi-res single; top of the rep, arms straight — a bottom-of-rep version is still wanted) — Parallel bar dips (bodyweight, no belt or plate). Front three-quarter view. Bottom of the rep: arms bent
   to about 90°, torso leaning slightly forward, knees bent with feet crossed behind.
6. ✅ **overhead-triceps.png** (17 Dec, from sheet; correct stretched position). The first attempt is kept as **cable-rope-overhead.png** (rope above the head, elbows flared, generic cable pose) — Overhead cable triceps extension. Standing facing away from a cable machine, staggered
   stance, side view. Rope behind the head, elbows pointing up beside the ears, arms bent (stretched position).
   Cable column can be simplified to a single black pole with a pulley.
7. ✅ **triceps-pushdown.png** (17 Dec, hi-res single) — Cable triceps pushdown. Standing facing a cable pulley, side view. Rope pushed down,
   arms straight, elbows pinned at the sides, slight forward lean.

## Pull

8. **lat-pulldown.png** (needed again 21 Dec for post 029 pulldowns; used muscle busts) — Lat pulldown. Seated at a pulldown machine, thighs under the pads, front three-quarter view.
   Wide grip, bar pulled down to the upper chest, chest up, elbows down and back.
9. **pull-up.png** — Pull-up. Hanging from a bar, front view, overhand grip a bit wider than shoulders. Top of the rep:
   chin above the bar, legs straight or slightly crossed.
10. **cable-row.png** (needed again 12 Dec for post 015 rows) — Seated cable row. Sitting on the floor platform, feet on the foot plate, side view. Handle pulled
    to the stomach, torso upright, elbows behind the body, chest up.
11. **db-row.png** (needed 12 Dec for post 015 chest-supported / one-arm row) — One-arm dumbbell row. One knee and one hand on a flat bench, side view, back flat. Working arm pulls
    the dumbbell to the hip, elbow pointing up and back.
12. **rear-delt-fly.png** — Bent-over rear delt fly. Standing, hinged at the hips with a flat back, front three-quarter view.
    Arms raised out to the sides, dumbbells at shoulder height, elbows slightly bent.

## Arms

13. ✅ **incline-curl.png** (17 Nov; low arm at his side rather than behind, no wristband on that wrist) — Incline dumbbell curl. Sitting back on a bench set at about 45°, front three-quarter view. Arms
    hanging straight down behind the body (stretched position), palms forward, one arm optionally mid-curl.
14. **preacher-curl.png** — Preacher curl. Seated at a preacher bench, side view. Upper arms resting on the angled pad,
    EZ bar about halfway up, elbows still on the pad.
15. **hammer-curl.png** — Hammer curl. Standing, front three-quarter view. Neutral grip (thumbs up). One dumbbell curled
    to the shoulder, the other arm straight at the side.

## Checks before uploading
- Same face mask, cyan eyes, wristbands and shoes as the existing poses.
- Hands actually holding the equipment (no extra or melted fingers), correct number of plates on both bar ends.
- No text or watermark anywhere. Background fully transparent.

## Feelings (for the new "what you feel" posts — high priority)

16. ✅ **sore-shoulder.png** (17 Nov; red pain bolts included, one wristband only) — Standing, front three-quarter view, one hand holding the opposite shoulder, wincing (eyes squinted).
17. **sore-legs.png** (needed again 29 Nov for post 007 leg soreness; used sore-shoulder instead) — Walking stiffly, slightly bent knees, one hand on the thigh, grimace. Side view.
18. **tired.png** (needed 23 Dec for Reel 031 always tired; used crossed) — Sitting on a flat bench, elbows on knees, head down, towel over the neck.
19. **confused.png** — Standing, scratching the back of the head, one eyebrow raised (mask wrinkle), shrug.
20. **pump.png** — Front double biceps, arms visibly bigger, small cyan sparkle lines around the arms.
21. **stretch.png** — Doorway-style chest stretch: one forearm on a black vertical post, chest turned away. Side view.
22. **wrist.png** — Standing, holding one wrist with the other hand, looking at it. Front view.
23. **sore-elbow.png** (needed 10 Dec for post 013; used sore-shoulder) — Standing, front three-quarter view, one hand holding the opposite elbow, wincing, small red pain bolts at the elbow.
24. **skull-crusher.png** (needed 10 Dec for post 013) — Lying on a flat bench, side view, EZ bar lowered behind the top of the head, elbows pointing up, upper arms slightly angled back.
25. **squat.png** (needed 11 Dec for post 014 skinny legs; used dumbbell; needed again 19 Dec for Reel 027, used a code-drawn squat) — Barbell back squat. Side view, bottom of the rep: thighs just below parallel, bar on upper back, chest up, heels flat.
26. **rdl.png** (needed 11 Dec for post 014; used point; needed again 27 Dec for Reel 035, used point/dumbbell) — Romanian deadlift. Side view, hinged at the hips with a flat back, slight knee bend, barbell at mid-shin close to the legs.
27. **calf-raise.png** (needed 11 Dec for post 014; needed again 26 Dec for Reel 034, used muscle-calves; used shoulder-press-standing in the Reel, no pose on the slide) — Standing calf raise on a step edge, side view, heels high, holding one dumbbell at the side.
28. **sore-back.png** (needed 12 Dec for post 015 lower back on rows; used sore-shoulder; needed again 29 Dec for Reel 037, used thumbsdown) — Standing, side three-quarter view, one hand pressed on the lower back, slight lean forward, wincing, small red pain bolts at the lower back.
29. **band-pull-apart.png** (needed 13 Dec for post 016 posture; used dumbbell/point) — Standing, front view, arms straight out in front at chest height, light resistance band (black) stretched wide, shoulder blades squeezed, chest up.
30. **hunched.png** (needed 13 Dec for post 016; used crossed) — Standing, side view, rounded shoulders and head pushed forward, looking at a phone in one hand, slightly sad face.
31. **farmer-carry.png** (needed 14 Dec for post 017 grip; used dumbbell) — Walking, side three-quarter view, a heavy dumbbell in each hand at the sides, chest up, shoulders back, determined face.
32. **dead-hang.png** (needed 14 Dec for post 017 grip; used flex) — Hanging from a black pull-up bar with straight arms, front view, feet off the ground, forearms tense.
33. **push-up-fists.png** (needed 16 Dec for Reel 019 wrists; used dumbbell) — Push-up position, side three-quarter view, on closed fists (knuckles down), body straight, wrists straight in line with forearms.
34. **crunch.png** (needed 25 Dec for Reel 033 neck on crunches; used crossed / muscle-abs) — Lying on the floor, side view, knees bent, arms crossed on the chest, shoulders curled up off the floor, chin slightly tucked, eyes up.
35. **neck-curl.png** (needed 30 Dec for Reel 038 thin neck; used point/dumbbell) — Lying face up on a flat bench, head off the end, a small plate held on the forehead with both hands, chin tucked toward the chest. Side view.
36. **rear-delt-fly.png** (needed 1 Jan 2027 for Reel 040 rear delts; used lateral-raise/point/dumbbell) — Bent over at the hips, flat back, side three-quarter view, light dumbbells raised out to the sides with slightly bent elbows, shoulder blades squeezed.
