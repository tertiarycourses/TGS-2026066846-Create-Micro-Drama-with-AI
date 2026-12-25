---
name: higgsfield-reference-sheets
description: Makes the reference sheets that keep a micro drama consistent from shot to shot - character sheets (full-body front with the head left out, full-body back, face close-up, on plain grey), looks for flashbacks and changes, prop sheets showing every angle and state, and empty location plates - with Higgsfield image models, and logs each one in the Prompt Log. Use for "character sheet", "reference sheet", "consistent character", "her face keeps changing", "prop sheet", "location plate", "make a flashback outfit", or Lab 4 of Create Micro Drama with AI.
---

# Higgsfield reference sheets

Faces changing between scenes is one of the biggest problems in AI micro drama, and viewers stop watching the moment they notice. The cure is to build every recurring person, prop and place once, as a sheet, and attach that sheet to every picture and clip it appears in.

**If it shows up twice, it gets a sheet.**

## 1. Plan the sheet list

From the shot list and the series bible, list every person, prop and place that appears in more than one shot. Kueh Heiress, episode 1:

| Sheet name | Kind | Why |
|---|---|---|
| MeiLinSheet | character | in shots 1, 2, 6, 8 |
| DarrenSheet | character | in shot 4, and episodes 2 to 6 |
| TinSheet | prop, with states | closed, open, one card missing |
| ShopNight | location | every interior shot |

Name each reference once and use exactly that name everywhere in the chat and the prompts (MeiLinFace, MeiLinOutfit, MeiLinSheet). With several characters and versions, a clear name stops an older version from slipping into a scene.

## 2. Character sheet: face, outfit, then the sheet

Rules for every character sheet:

1. **Plain grey background.** Not white, not black.
2. **Three panels, 16:9:** full-body FRONT, full-body BACK, and a FACE CLOSE-UP.
3. **Leave the head out of the full-body front panel.** The face comes only from the close-up. If the sheet shows two faces, the video model may take one face in one shot and the other in the next. One face reference keeps the face the same.
4. **One signature detail** nobody else has (Mei Lin's thin silver watch).
5. Same outfit in both body panels; photographic; no text, no logo, no watermark.

Steps:

1. **Face** - a portrait on its own, 3:4. Describe age, origin, skin tone, eye colour, hair, build. Generate three or four options and let the user pick; reject any washed-out or plastic face. Name it MeiLinFace.
2. **Outfit** - a flat-lay of the clothes and the signature accessory on grey, 3:4. Name it MeiLinOutfit. A small detail such as jewellery gets its own close-up, attached as well.
3. **Sheet** - combine face and outfit into the three-panel sheet, 16:9, with MeiLinFace and MeiLinOutfit attached in that order. Name it MeiLinSheet.

Sheet prompt (copy-ready):
```text
Character reference sheet, 16:9, plain mid-grey studio backdrop, even soft studio light, photographic, natural skin texture.
Three panels side by side:
LEFT: full-body front view of the woman wearing the outfit from image 2, standing straight, arms relaxed. The head is left out of this panel: the frame stops at the neck.
MIDDLE: full-body back view, same outfit, same low ponytail seen from behind.
RIGHT: close-up of the face from image 1, front view, neutral expression, shoulders visible.
The woman: 27, Singaporean Chinese, shoulder-length black hair in a low ponytail, pale blue office shirt with sleeves rolled to the elbow, dark trousers, thin silver watch on the left wrist.
Exactly one face in the whole sheet, in the right panel. No text, no logo, no watermark.
References: image 1 = MeiLinFace, image 2 = MeiLinOutfit.
```

## 3. Looks: the same person, changed

A flashback outfit, hair let down, glasses off, an injury, a younger self: edit the approved sheet, do not start again. Attach MeiLinSheet and ask for only the change: "Same woman, same face and build. Change only: hair down, no ponytail, school uniform. Keep the three panels and the grey background." Name it MeiLinTeenSheet. Put the two sheets side by side: it must clearly be the same person.

## 4. Prop sheets: every angle and every state

One image per prop, on grey, showing it from several angles AND in every state it appears in across the episode. A wine glass would be full, empty and shattered. The tin:

```text
Prop reference sheet, 16:9, plain grey background, photographic, even light, no text.
Six views of one dented vintage biscuit tin, faded red and gold, round, palm-sized dents on the lid:
front closed; three-quarter closed; top-down closed; lid off with a row of handwritten recipe cards inside;
top-down open with one empty gap in the row of cards; the lid alone, inside face up.
Handwriting on the cards is not readable. No brand names.
```

A prop that carries a face (a portrait on the wall) is made with that character's sheet attached, so the painting matches.

## 5. Location plates: empty rooms, three-quarter view

A location is an EMPTY wide still; people come from their own sheets. Use a three-quarter view that shows more of the layout than a straight-on shot, so the model does not have to guess the rest of the room when the angle changes.

```text
Location plate, 9:16, empty interior of a small heritage kueh shop in a Singapore shophouse at night, three-quarter view from the doorway.
Glass display counter on the left with bamboo steamer baskets, green-and-white mosaic floor, wooden shelves with glass jars, one warm tungsten bulb above the counter, blue street light through the shutter slats.
No people. No readable signs or text. [paste look.md]
```
A one-off space (a dressing room seen once) needs no plate: attach the main location as a style reference and describe the new room in the clip prompt.

## With the Higgsfield connector (Claude + MCP)

1. Load Higgsfield's own workflow first: `get_preset_instructions` with `{"preset": "/character-sheet"}`. It casts each character, picks the style route and writes each sheet prompt with Higgsfield's own text. Follow it for the character pictures; use this skill for the prop and location sheets, the naming and the Prompt Log.
2. Model choices that workflow uses for Realism: faces `soul_2` at 3:4 with no attachment; sheets and look sheets `gpt_image_2_6` at 16:9, 2K; edits and other styles `seedream_5_5`. Check them with `models_explore` (action `get`) before you rely on them.
3. Price first: `estimate_image_cost` for each kind of picture. Show the total and wait for a yes.
4. Faces, outfits, props and locations do not depend on each other: send them together with `generate_image_batch`. Sheets wait for their face and outfit job ids.
5. `jobs_wait`, then one `show_generation_by_ids` call. Stop after the faces for the user's pick, and again after each sheet before making its looks.
6. **One face per sheet.** If a finished sheet shows a face in the left or middle panel, make it once more with the problem stated; if it fails again, show it and say what is wrong.

## In the Higgsfield web app (no Claude)

Image tab, the same models, paste the same prompts, attach the face and outfit images in the stated order, set 16:9 for sheets and 3:4 for faces and outfits. Download each result with its sheet name as the file name.

## Fix a sheet by describing it

Point at the problem in plain words ("the left panel still shows her face", "the watch is on the wrong wrist", "the ponytail is too high") and regenerate only that sheet with the change. Do not download, rewrite and re-upload elsewhere.

## Log every sheet (course Prompt Log)

`prompt-log.csv`, columns exactly:
```
shot,version,tool,prompt,result_vs_script,change_made,accepted
```
Use a shot id that contains `char` for character sheets (the checker looks for it): `char-mei-lin`, `char-darren`. Props and places: `prop-tin`, `bg-shop-night`. Tool = `Higgsfield image`. One row per version; later versions record the ONE change; exactly one `yes` per sheet.

## Stops

- Quote before generating; wait for "yes" to that total.
- Stop after faces (user picks) and after each sheet (user approves) unless the user asked to run without stops.

## Checks

```bash
python3 scripts/prompt_log_check.py outputs/prompt-log.csv   # after the video shots are logged too
```
By hand: one face per character sheet; grey background; signature detail visible; prop states match the script; locations are empty. Fictional people only: never a real person's face, a celebrity look-alike or a real brand.
