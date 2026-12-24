---
name: micro-drama-edit
description: Edits a vertical micro drama episode from its generated clips into a finished 1080x1920 episode - in LahLah Video (one button from LahLah Drama, or a lahlah-edit.json hand-off that Claude can drive through its MCP server), by hand in CapCut, or entirely in Claude with Higgsfield's editing tools or ffmpeg - and applies the cinematic finish (hook by second 3, freeze-frame black-and-white cliffhanger, name cards, captions above the app buttons, white-flash flashbacks, music under the voices). Use for "edit episode 1", "cut the clips together", "add captions", "freeze the last frame", "make it look like a real show", "open the hand-off in LahLah Video", or Lab 5 of Create Micro Drama with AI. Writes edit-decision-list.csv in the course format.
---

# Micro drama edit

Separate clips become one episode when the cuts, the sound and the look agree. Choose a route, then apply the same finishing recipe.

## Choose the route

| Route | Who drives | Best for | Practical Exam |
|---|---|---|---|
| A. LahLah Video (the course route) | you, or Claude through its MCP server | LahLah Drama sends the clips, captions and end card to the timeline in one press | Task 4 asks for a screenshot of YOUR editing timeline with the episode in the preview: use A or B |
| B. CapCut by hand | you | a good second choice if you know CapCut or cannot install LahLah Video | the CapCut timeline counts as your editing timeline |
| C. All in Claude | Claude | a fast rough cut or a daily show; Higgsfield editing tools or local ffmpeg | finish or screenshot it in A or B for the exam |

## The cinematic finishing recipe

Details, timings and settings are in `references/cinematic-finishing.md`.

1. **Hook first.** The first image is the loudest moment and it is over by second 3. Never open on a logo or a recap.
2. **Cut on action.** Leave a movement half-finished in one shot and finish it in the next. Trim every shot to its beat; no shot over 10 s, average under 8 s.
3. **Match the joins.** Same colour adjustment on every shot from the same place; flip a shot to fix an eyeline; cover a bad join with a sound that starts before the cut.
4. **Name card** the first time each character appears ("MEI LIN · the granddaughter"), small, upper third, 2 s.
5. **Flashback** = a dreamy look (lower contrast, a little glow, warmer or desaturated) with a white flash going in and a white flash coming out, so it is clear we went back in time.
6. **Captions** for every line, because many people watch with the sound off: two lines at most, large, high contrast, above the app buttons. Keep the top 10% and the bottom 20% of the frame clear, and the lower right (like, comment, share). Correct every name and Singlish word by hand.
7. **Sound**: dialogue first (peaks near -6 dB), room tone under everything so silence never drops to nothing, a sound effect on each action, music last and 12 to 18 dB below the dialogue.
8. **The cliffhanger ending**: freeze the last frame on the reaction face, pull the colour out (black and white), hold 1.5 to 2 s, then the end card typed in the editor: "EP 2 · TOMORROW 8PM".
9. **Export** 1080x1920, 30 fps, MP4 (H.264, AAC). Watch it on a phone held upright before anyone else sees it.

## Route A: LahLah Video

1. Open LahLah Video and switch on Settings, API, Allow API control (once). In LahLah Drama press Export, add your clips in step 3, then press **Open episode 1 in LahLah Video**. Every shot lands on the timeline in order, with the captions from the script and the end card.
2. No LahLah Drama? `higgsfield-video` writes `lahlah-edit.json` (schema `lahlah-edit/1`) next to the clips. In LahLah Video use File > Open edit... and choose it.
   Then edit: drag a clip's edge to trim, press S to split, right-click a clip for a freeze frame, and give the last shot the Noir look.
3. Optional: with the LahLah Video MCP server connected, Claude drives the edit while you watch. Tools: `status` (call first), `open_handoff` (path to lahlah-edit.json), `add_clips`, `run_command` (plain-English edits from the command bar list, such as "go to 52 seconds", "split here", "make it black and white", "add crossfade", "add text 'MEI LIN' at 3 seconds"; type `help` in the app for the full list - the freeze frame itself is a timeline action, right-click the clip), `get_timeline`, `set_captions` (SRT or a list), `snapshot` (check a frame exactly as it will export), `export` (preset `tiktok` or `youtube_shorts`) and `export_status`, `save_project`.
   - Claude Code: `claude mcp add lahlah-video -- npx -y https://github.com/alfredang/LahLahVideo/releases/latest/download/lahlah-video-mcp.tgz`
   - Claude Desktop: install the `lahlah-video.mcpb` extension from the LahLah Video releases page.
   - In the app: Settings > API > Allow API control must be on.
4. Check frames with `snapshot` at the hook (t = 1), each name card, and the last frame. Then `export(preset: "tiktok", resolution: "1080p")` and poll `export_status` until done.
5. "Prefer CapCut?" LahLah Video has a button that hands the trimmed clips and a captions file to CapCut.

## Route B: CapCut by hand

1. New project, ratio 9:16. Import `clips/`, `audio/` and the stills. Drop shots in shot-list order.
2. Trim to the beat sheet; cut on action. Log every cut in `edit-decision-list.csv` as you go.
3. Adjust: copy one colour adjustment onto every shot from the same location.
4. Text: a name card for each first appearance; Auto captions, then correct by hand; place them above the bottom 20%.
5. Flashback: Effects > a soft glow or dream filter on the flashback clips, and a white flash transition in and out.
6. Last shot: freeze frame on the face, Adjust > Saturation all the way down, 2 s, then the typed end card.
7. Audio: voices, room tone, SFX, music under the voices.
8. Export 1080p, 30 fps, MP4. Screenshot the timeline with the episode in the preview (Practical Exam Task 4).

## Route C: entirely in Claude

**Higgsfield editing tools (connector).** For effects or edits on existing clips, load Higgsfield's workflow with `get_preset_instructions` `{"preset": "/editing-room"}`. For cutting finished files together, changing the soundtrack or burning in captions, load `{"preset": "/video-montage"}`. For sound effects on frames, `{"preset": "/video-sound-design"}`. Follow the loaded workflow; these jobs are billed, so quote and ask first.

**Local ffmpeg.** Exact commands for normalising clips, the freeze-frame black-and-white ending, white flashes, name cards, burned-in captions placed above the buttons, music ducking and the export are in `references/ffmpeg-recipes.md`. Captions and name cards are burned in with `scripts/burn_text.py` (Pillow + the built-in overlay filter), because many ffmpeg builds lack `drawtext` and libass. After rendering, extract frames at the hook, each name card and the last second and look at them before reporting.

**Describe fixes in plain language.** "The receptionist stops talking for no reason: add a head shake before she stops." Claude edits only those clips; the rest of the episode stays the same. If two seconds are wrong, regenerate two seconds (higgsfield-video), not the scene.

## The edit decision list (course format)

`edit-decision-list.csv`, columns exactly:
```
shot,in_sec,out_sec,length_sec,reason_for_the_cut,continuity_fix
1,0,3,3,cut the moment the gap is seen: the question is asked,
4,20,27,7,cut on his hand reaching out: the paper finishes the move in shot 5,flipped shot 4 so Darren looks screen-left towards Mei Lin
8,53,60,7,freeze on her eyes; colour pulled out; end card typed,
META:captions_in_safe_zone,,,,yes,
META:dialogue_peak_db,,,,-6,
META:music_below_dialogue_db,,,,15,
META:export,,,,1080x1920 30fps mp4,
```
Every cut has a reason; at least one continuity fix is logged; total 55 to 65 s; hook 3 s or less.

## Stops

Higgsfield editing, upscaling or regeneration jobs cost credits: quote, show the total, and wait for a yes. Local ffmpeg and LahLah Video exports are free.

## Checks

```bash
python3 scripts/edit_check.py outputs/edit-decision-list.csv   # must print RESULT: EDIT OK
ffprobe -v error -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of compact outputs/kueh-heiress-ep1.mp4
```
The file must be 1080x1920, about 30 fps and 55 to 65 s. Then: captions readable and inside the safe zone; no line drowned by music; the last frame is the frozen face.
