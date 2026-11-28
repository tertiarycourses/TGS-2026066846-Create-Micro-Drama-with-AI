---
name: micro-drama-cover-trailer
description: Designs the covers and the trailer that make people click a micro drama series - a 3:4 cover for drama-app grids, a 9:16 cover for Shorts and Reels, a title-only and a no-title version, and a 60 to 90 second trailer that alternates a narrator with real lines from the episodes and ends with a white flash into a motion poster - using Higgsfield image, video and voice models. Use for "make the cover", "poster", "thumbnail for my series", "trailer", "ad for the series", "promo", "motion poster", or Lab 6 of Create Micro Drama with AI.
---

# Micro drama covers and trailer

A finished series gets no views until people click on it. On drama apps people pick from a grid of covers; on TikTok and Shorts the first frame and the trailer do the work.

Make covers and the trailer once episodes 1 to 3 exist, so they show real moments and the faces match.

## 1. Covers: four versions of one image

| Version | Ratio | Where it is used |
|---|---|---|
| App cover | 3:4 | Drama-app grids (about 3:4; check each app's spec), playlist tiles |
| Vertical cover | 9:16 | TikTok, Reels and YouTube Shorts cover frame; series page |
| Title only | 9:16 | The last frame of the trailer, a pinned post |
| No title | 9:16 | The end frame the motion poster grows into |

Rules:
- Show the **loudest moment** of episode 1, or the central conflict in one picture: the person, the prop and the threat.
- **Attach the sheet** of everyone on the cover, so the faces match the episodes.
- **The title is lettered big** and reads at thumbnail size: two to four words, high contrast, at the top or the bottom, never across a face. Gold or white lettering on a dark band is the look the top shows use.
- The viewer should know the genre before pressing play: revenge, romance, inheritance.
- Leave the bottom 20% and the right edge clear on 9:16 versions (the app's buttons).
- No real people, no real brands or logos, no famous show's title or style.

Cover prompt (copy-ready, 3:4):
```text
Drama series cover, 3:4, photographic, cinematic.
Foreground: Mei Lin from image 1 (low ponytail, pale blue office shirt, thin silver watch) holding a dented vintage biscuit tin from image 2, looking straight at the viewer, determined.
Behind her, slightly out of focus: Vivian from image 3 (sharp grey bob, cream blazer, jade bangle) watching her, arms folded.
Setting: a heritage kueh shop at night, one warm bulb, teal street light, steam.
Title lettered at the top in large gold serif capitals: THE KUEH HEIRESS. Small line under it: A MICRO DRAMA.
Nothing else written. No logos. [paste look.md]
References: image 1 = MeiLinSheet, image 2 = TinSheet (closed), image 3 = VivianSheet.
```
Then the 9:16 version (same prompt, 9:16, title in the upper third), the title-only version, and the no-title version (remove the title line, say "no text").

## 2. The trailer (60 to 90 seconds)

The trailer tells the whole story up to the big reveal, then stops. It switches between a narrator and the characters' own lines.

1. **Write the voice-over**: about 10 short narrator lines, one per shot, with the episode shot that goes under each. After most narrator lines, a real line from the episode plays. Template and a full example: `references/trailer-template.md`.
2. **Generate the narration**: one voice, steady and dramatic. Paste all lines into one audio job.
3. **Make the motion poster**: a 5-second video that ends on the no-title cover, e.g. a slow pull-back from the tin to the whole cast, with the cover attached as the last frame.
4. **Edit** (micro-drama-edit): narration on the timeline first; the matching shot under each line; mute the episode sound under the narrator and let it play in the gaps; music under everything; captions; end with a white flash into the motion poster and the title sliding into place on the last line.
5. **Call to action** on the last line and in the caption: "Watch EP 1 now" or "Tap the series to see what Mei Lin does next."

Trailer prompt for Claude:
```text
Write a 75-second trailer voice-over for The Kueh Heiress, using episodes 1 to 3.
Return a table: line_no, narrator_line (12 words or fewer), real_line_after (an exact line from the scripts, or blank), shot_under_it (episode and shot number).
Rules: 10 narrator lines; tell the story up to the biggest reveal and stop before its answer; at least 5 real lines from the episodes; the last line is a call to watch the series; no spoilers past episode 3.
SCRIPTS: [paste]   SHOT LISTS: [paste]
```

## With the Higgsfield connector (Claude + MCP)

1. **Price first**: `estimate_image_cost` (four covers), `estimate_video_cost` (one 5 s motion poster), `estimate_audio_cost` (the narration). Show the total and wait for a yes.
2. Covers: `generate_image_batch` with `gpt_image_2_6` (check with `models_explore` first), 3:4 and 9:16, the sheets attached in order.
3. Narration: `list_voices` to pick a narrator voice, then `generate_audio` with all lines in order.
4. Motion poster: `generate_video` with `seedance_2_5`, 9:16, 5 s, the no-title cover attached as the last frame (use the frame-role name the model lists in `models_explore`).
5. `jobs_wait`, then `show_generation_by_ids` for all of them.
6. For thumbnail-only work Higgsfield also has a `thumbnail-generation` workflow (`get_preset_instructions` with `{"preset": "/thumbnail-generation"}`).

In the Higgsfield web app: the same prompts in the Image, Audio and Video tabs.

## Files

```
publish/covers/cover-3x4.png  cover-9x16.png  cover-9x16-title-only.png  cover-9x16-no-title.png
publish/trailer/trailer-vo.csv  narration.mp3  motion-poster.mp4  kueh-heiress-trailer.mp4
```
Log each cover and the motion poster in `prompt-log.csv` (tool `Higgsfield image` / `Higgsfield video`), one accepted version each.

## Stops

Quote every paid job and wait for a yes. A remake is quoted again.

## Checks

- At thumbnail size (about 200 px wide) the title is readable and the face is recognisable.
- Every face on a cover matches its sheet.
- The trailer stops before the answer, ends on the motion poster and says where to watch.
- The AI label is on when the trailer is posted.
