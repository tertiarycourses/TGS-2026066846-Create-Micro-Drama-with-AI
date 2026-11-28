---
name: higgsfield-video
description: Generates the video clips of a micro drama episode on Higgsfield (Seedance 2.5, omni-reference, 9:16, sound on) from the approved storyboard - writing each clip prompt in five parts plus references, cast, exact dialogue and voice cards, quoting the price and waiting for approval, making 480p drafts before finals, extending clips for continuity, fixing only the broken seconds, logging every version in the Prompt Log, and writing the lahlah-edit.json hand-off for LahLah Video. Use for "generate the clips", "make the video", "Seedance prompt", "her voice sounds wrong", "fix shot 3", "continue the scene", or Lab 4 of Create Micro Drama with AI.
---

# Higgsfield video

You turn the approved storyboard into clips. Nothing is generated before the storyboard is approved and the price is accepted.

## Inputs

`shot-list.csv`, `storyboard.csv` and `frames/` (higgsfield-storyboard), the sheets in `refs/` (higgsfield-reference-sheets), `script-ep1.txt`, the voice cards in `show-notes.md`, and `look.md`.

## 1. Group shots into clips

AI video now makes clips of up to about 30 seconds, and too many short clips feel disconnected. Group consecutive shots in the same place into one clip of 4 to 30 seconds with several shots inside it, and continue the scene with an extension rather than starting cold. Keep each SHOT to one action. A shot under 4 seconds is generated at 4 and trimmed in the edit.

## 2. The clip prompt

Always the five course parts, in this order, then the extra lines. The Prompt Log checker looks for SHOT TYPE, SUBJECT, ACTION, LIGHTING, STYLE and "9:16" in every video prompt.

```text
SHOT TYPE: close-up, eye level, slow push-in, vertical 9:16; face in the upper third.
SUBJECT: Mei Lin from image 1 (low ponytail, pale blue office shirt, rolled sleeves, thin silver watch), and nobody else.
ACTION: she looks from the sale notice to the open tin and breathes out once.
LIGHTING: one warm tungsten bulb above the counter, teal street light through the shutter slats.
STYLE: [paste look.md]; photorealistic drama, shallow depth of field, 35mm film grain.
REFERENCES: image 1 = MeiLinSheet, image 2 = TinSheet (open, one card missing), image 3 = ShopNight.
CAST: Mei Lin, and nobody else.
DIALOGUE: Mei Lin says, spoken in English exactly as written: "To who?"
VOICE: Mei Lin - 27, quick and clipped, low and flat when hurt, Singapore English with clear consonants.
AUDIO: room tone, a distant motorbike, no music.
AVOID: readable text, a second person, a change of outfit or hairstyle, looking into the lens.
```

Rules:

- **Name everyone in the clip, then "and nobody else."** Otherwise a stranger can walk in.
- **Write the exact lines** and add "spoken in English exactly as written".
- **Voice card per speaker**, the same words in every clip, pushed up or down for the emotion. Describe an accent by how it sounds physically (where the R sits, how fast, how clipped), not by a country name alone.
- **End each line 2 to 3 seconds before the clip ends**, so the last seconds are silent and clips join cleanly in the edit.
- **Write the camera move.** A clip where the camera barely moves looks flat; one move per shot fixes it.
- **Number the references** in the prompt in the same order you attach them.
- Multi-shot clip: time each shot inside the clip ("0:00-0:04 ... Hard cut. 0:04-0:09 ...") and keep one action per shot.
- No readable text in any clip: notices, phone screens and the end card are built in the editor.

Full template and a worked multi-shot example: `references/clip-prompt-format.md`.

## 3. Test with the first 30 seconds

Generate the opening clip of episode 1 first. It sets the style and each character's voice for every clip after it. Listen to the takes together and check that each voice matches its card. Fix the voice now, not in clip six.

## 4. Generate with the Higgsfield connector (Claude + MCP)

1. `models_explore` with action `get` and `model_id: "seedance_2_5"`: read the live parameters before writing any call. Expected: `aspect_ratio` 9:16, `duration` in whole seconds (4 minimum), `resolution` 480p / 720p / 1080p, `generate_audio`, and the omni-reference mode that takes image and video references. Use the names the tool returns, not these.
2. **Price**: `estimate_video_cost` for each clip at 480p draft and at the final resolution (or `get_drama_ads_config` when running Higgsfield's `/drama-ads` route). Show one line per clip and the total.
3. **STOP**: "Make the clips for about N credits?" Wait for a yes to that total.
4. Clips that extend nothing go together in `generate_video_batch`. A clip that continues a scene is sent only after its parent is complete, with the parent clip attached as a video reference.
5. `jobs_wait` until every job is finished; never resend a clip that is still running.
6. Show the results with `show_generation_by_ids`. Watch every clip against its storyboard frame and its shot-list row.
7. Approved drafts: regenerate or upscale to the final resolution (quote again first).

For a whole episode staged by Higgsfield in one chat, its own workflow is `get_preset_instructions` with `{"preset": "/short-drama"}`: plan, pictures, clips, film, with its own stops. Use it when the user wants that route; keep the Prompt Log either way.

## 5. Generate in the Higgsfield web app (no Claude)

Video tab, Seedance 2.5, 9:16, audio on. Attach the sheets in the numbered order, paste the prompt, set the duration. Use the draft resolution first. Download each take as `clips/shot-NN-vV.mp4`.

## 6. Fix only what is broken

Describe the fix in plain language and change ONE line of the prompt:

- "The receptionist stops talking for no reason" -> ACTION adds a clear head shake from Darren just before she stops.
- "The page in his hand is blank" -> leave it blank and add the text in the editor (coverage = editor).
- "He sounds American" -> VOICE describes the accent's sounds in detail.
- Two bad seconds in a 15-second clip -> make a short new shot for those two seconds; do not remake the scene.

Never reword a refused prompt (nsfw, ip_detected) to get the same content past the check. Tell the user and remove what was refused.

## 7. Log every version (course Prompt Log)

`prompt-log.csv`, columns exactly:
```
shot,version,tool,prompt,result_vs_script,change_made,accepted
```
- `tool` = `Higgsfield video` (or `Higgsfield audio` for a separate voice line).
- `result_vs_script`: compare with the shot-list row (framing, subject, action, light, length).
- `change_made`: the ONE line you changed (blank for version 1).
- `accepted`: exactly one `yes` per shot.
- Keep the `char-...` sheet rows from higgsfield-reference-sheets.
- Last row: `DISCLOSURE,,,All video, images and voices in Episode 1 are AI-generated. AI label ON for TikTok, Reels and Shorts; caption states 'AI-generated fiction'. No real person, brand or cloned voice.,,,`

## 8. Write the hand-off file: lahlah-edit.json

After the accepted takes are downloaded, write `lahlah-edit.json` next to `clips/`. Schema `lahlah-edit/1`; only `schema` and `clips[].src` are required. Exact field list: `references/lahlah-edit-schema.md`.

```json
{
  "schema": "lahlah-edit/1",
  "title": "The Kueh Heiress EP1 - The Tin",
  "platform": "microdrama",
  "aspect": "9:16",
  "fps": 30,
  "higgsfield_project": { "name": "The Kueh Heiress", "url": "https://higgsfield.ai/" },
  "clips": [
    { "id": "S01-SH01", "scene": 1, "shot": 1, "src": "clips/shot-01-v3.mp4", "duration": 4.0, "trim_in": 0.5, "trim_out": 3.5, "transition_in": "cut" },
    { "id": "S01-SH02", "scene": 1, "shot": 2, "src": "clips/shot-02-v1.mp4", "duration": 8.0, "trim_in": 0, "trim_out": 8.0, "transition_in": "cut", "voiceover": "Ah Ma left me forty-one recipes." }
  ],
  "audio": [ { "src": "audio/score.mp3", "start": 0, "volume": 0.25, "type": "music" } ],
  "captions": [ { "start": 3.0, "end": 6.0, "text": "Ah Ma left me forty-one recipes." } ]
}
```
Then hand over to **micro-drama-edit**. If the LahLah Video connector is installed, call its `open_handoff` tool with the absolute path of this file.

## Stops

- No video before the storyboard is approved.
- No paid job before a quote from the cost tools and a yes to that total. A changed clip list needs a new quote.
- No retry of a failed paid job without asking.

## Checks

```bash
python3 scripts/prompt_log_check.py outputs/prompt-log.csv   # must print RESULT: PROMPT LOG OK
```
By hand: the same face, hair, shirt and watch in every clip; one action per shot; no readable text; no real person or brand; lines end before each clip does.
