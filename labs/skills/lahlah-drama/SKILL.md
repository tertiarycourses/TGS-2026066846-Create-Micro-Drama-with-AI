---
name: lahlah-drama
description: Helps the user plan a vertical micro drama in LahLah Drama, the free course app for Mac and Windows - story and characters, episode plan, outline, script, shot list, storyboard and five-part prompts, each with a PASS or FIX check - then save the prompts and pictures as one ZIP for filming, add the finished clips back by file name, and open the episode in LahLah Video with one button. Use for "open LahLah Drama", "import my series bible", "why does it say FIX", "save the prompts for Higgsfield", "add my clips", "send the episode to LahLah Video", or Labs 2 to 5 of Create Micro Drama with AI. Needs no AI account and no credits for the planning steps.
---

# LahLah Drama

LahLah Drama runs on the user's own computer. It holds the whole series in one place, checks each page against the course rules, and passes the work on: prompts and pictures to the video tool, finished clips to LahLah Video.

Source: github.com/alfredang/LahLahDrama (README, 25 Dec 2026).

## Install

Download the installer, open it once, and choose **The Last Cup** at the top left to see a finished series.

| Computer | File |
|---|---|
| Mac, Apple silicon | https://github.com/alfredang/LahLahDrama/releases/latest/download/LahLahDrama_aarch64.dmg |
| Mac, Intel | https://github.com/alfredang/LahLahDrama/releases/latest/download/LahLahDrama_x64.dmg |
| Windows | https://github.com/alfredang/LahLahDrama/releases/latest/download/LahLahDrama_x64-setup.exe |

The installers are not signed. On a Mac: System Settings, Privacy & Security, scroll down, Open Anyway. On Windows: More info, then Run anyway. Series are saved in the folder `LahLah Drama` in the user's home folder.

## The pages, in order

| Page | What the user does | What the app checks |
|---|---|---|
| Episodes, Story and characters | Import `series-bible.csv`, or type the logline, characters and places | One-line story, three characters with a want, an obstacle and a flaw |
| Episodes, Episode plan | Read the six rows and the tension bars | Tension never falls; no repeated ending; every episode ends on a question |
| Scripts, Outline and Script | Import `beat-sheet.csv` and `script.txt` | Hook over by second 3; 90 spoken words a minute; 12 words a line |
| Shots | Import `shot-list.csv` | One person and one action per shot; 10 seconds at most; readable text is typed in the editor |
| Storyboard | Press Generate storyboard with the practice writer | One panel for every shot |
| Prompts | Press Rebuild from the shot list, then change one part at a time | The same look words in every prompt; every version kept in the Prompt Log |
| Character Set, Location Set | Approve one reference picture for every person and every place | Everybody and every place in the shot list has a picture |
| Pre-Production check | Read the six lines, then press Download the Pre-Production Pack (PDF) | Story, script, shot list, both picture sets and prompts |
| Film the shots | Download everything for Higgsfield, film, add the clips | How many clips are in, for example "4 of 7" |
| Edit and publish | Open the episode in LahLah Video | Clips, captions and typed cards arrive in order |

Set **Writer** to **Practice (no AI)** when the user has their own text. It costs nothing. Its sample drafts are placeholders: the user rewrites them before they count as lab evidence.

## From prompts to finished clips on Higgsfield

1. Open **Film the shots**, under 2 Production. In step 2 choose **Higgsfield** and press **Download everything for Higgsfield**.
2. Unzip it. `prompts-ep01.txt` has one block per shot: the file name to save under, the length, the pictures to attach, and the prompt.
3. Film each block with **higgsfield-video** (Claude with the Higgsfield connector), or paste it into higgsfield.ai. Show the price and wait for a yes before anything is generated.
4. Save each clip under the name in its block, such as `ep01-shot-01.mp4`.
5. Film the shots, step 3: **Choose clips**, select them all, set **Made with** to **Higgsfield**, then press **Add clips**.
6. Open **Edit and publish**, under 3 Post-Production, and press **Open episode 1 in LahLah Video**. LahLah Video must be open, with Settings, API, Allow API control switched on. If the two do not connect, use File > Open edit... in LahLah Video and choose `lahlah-edit.json` from the episode's export folder.

## Course files

The app reads and writes the course's own files: `series-bible.csv`, `beat-sheet.csv`, `script.txt`, `shot-list.csv` (the nine course columns), `prompt-log.csv` and `edit-decision-list.csv`. If an import says a column is missing, compare the first row with the lab's template.

## How Claude uses this skill

1. Prepare the CSV files with micro-drama-story and higgsfield-storyboard, and tell the user which button imports each one.
2. When a page says FIX, ask the user to read out the line beside it. Suggest one change and let the user make it.
3. Hand the ZIP to higgsfield-video, and the finished episode to micro-drama-edit.

## Stops

Planning is free. The app can also send shots to Higgsfield itself, but paid generation is off until the user switches it on, and every paid batch shows its price first. Do not switch it on for them.

## Checks

From the lab folder, on the user's files:
```bash
python3 scripts/arc_check.py outputs/series-bible.csv
python3 scripts/shot_check.py outputs/shot-list.csv
python3 scripts/prompt_log_check.py outputs/prompt-log.csv
python3 scripts/edit_check.py outputs/edit-decision-list.csv
```
