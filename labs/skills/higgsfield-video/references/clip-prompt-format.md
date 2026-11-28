# Clip prompt format

## Order of lines

| Line | Required | What goes in it |
|---|---|---|
| SHOT TYPE | yes (course) | Size (ECU/CU/MCU/MS/WS/insert), angle, ONE camera move, "vertical 9:16", where the face sits |
| SUBJECT | yes (course) | Who or what, by reference number and identity words, "and nobody else" |
| ACTION | yes (course) | ONE action per shot; in a multi-shot clip, one action per timed shot |
| LIGHTING | yes (course) | Key source, direction, colour; same as the location plate |
| STYLE | yes (course) | The look.md sentence, lens, grain |
| REFERENCES | when attaching | "image 1 = MeiLinSheet, image 2 = TinSheet (open), image 3 = ShopNight, video 1 = clip 2 (continue from its last frame)" |
| CAST | when people appear | Every person in the clip, then "and nobody else" |
| DIALOGUE | when someone speaks | Speaker, then the exact line in quotes, "spoken in English exactly as written" |
| VOICE | when someone speaks | One fixed voice card per speaker |
| AUDIO | optional | Room tone, SFX on actions, "no music" (music is added in the edit) |
| AVOID | optional | Readable text, a second person, outfit change, looking into the lens |

The course Prompt Log checker requires SHOT TYPE, SUBJECT, ACTION, LIGHTING, STYLE and "9:16" in every video prompt.

## Worked multi-shot clip (Kueh Heiress EP1, shots 4 to 6, about 24 s)

```text
SHOT TYPE: three timed shots, vertical 9:16, faces in the upper third.
SUBJECT: Darren from image 1 (30, short hair, white shirt, lanyard, property folder) and Mei Lin from image 2 (low ponytail, pale blue office shirt, rolled sleeves, thin silver watch), and nobody else.
ACTION:
0:00-0:07 Medium shot, eye level, locked-off. Darren steps through the half-open shutter and holds out a blank sheet of paper.
Darren says, spoken in English exactly as written: "Thirty days, Mei Lin. After that, the shop is sold."
Hard cut.
0:07-0:14 Close-up, low angle, slow push-in on Mei Lin. She takes the sheet without looking at it.
Mei Lin says, spoken in English exactly as written: "To who?"
Hard cut.
0:14-0:24 Close-up, eye level, slow push-in. Mei Lin looks from the paper to the open tin and breathes out once. Silence for the last 3 seconds.
LIGHTING: one warm tungsten bulb above the counter, blue street light behind Darren through the shutter slats.
STYLE: early-2000s film look, warm bulb light, teal shadows, soft 35mm grain, shallow depth of field.
REFERENCES: image 1 = DarrenSheet, image 2 = MeiLinSheet, image 3 = ShopNight, image 4 = TinSheet (open, one card missing).
CAST: Darren and Mei Lin, and nobody else.
VOICE: Darren - 30, polite, uncomfortable, quick, Singapore English. Mei Lin - 27, quick and clipped, flat when hurt.
AUDIO: room tone, shutter rattle on his entrance, no music.
AVOID: readable text on the paper, a third person, a change of outfit, looking into the lens.
```

## Settings checklist (confirm with models_explore before use)

| Setting | Value |
|---|---|
| model | seedance_2_5 |
| mode | omni-reference (image and video references) |
| aspect_ratio | 9:16 |
| duration | 4 to 30 whole seconds |
| resolution | 480p draft first; 720p or 1080p for the accepted take |
| generate_audio | on (the model voices the dialogue) |
| references | sheets and plates in the order the prompt numbers them; the previous clip as a video reference when extending |

LahLah Drama recorded these with Higgsfield CLI 1.2.2 on 20 Nov 2026 (read-only, no job run): a 5 s 720p quote was 35 credits, 4 s was 28, 10 s was 70, 480p at 5 s was 15, and 3 s was refused (minimum 4). Prices change: always quote live.

## Continuity between clips

- Same room, back-to-back clips: make them in story order and attach the previous clip so the model continues from its last frame. If the video-reference limit is 30 s, trim the parent first.
- Take a still of where each person stands at the end of a clip and attach it to the next clip.
- Say in the prompt where each person stands and which hand holds the prop.
