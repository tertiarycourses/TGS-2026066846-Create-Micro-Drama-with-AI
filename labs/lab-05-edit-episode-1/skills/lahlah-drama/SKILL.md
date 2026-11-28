---
name: lahlah-drama
description: Installs and drives LahLah Drama, the course's local app that takes a vertical micro drama from a one-sentence premise through series bible, season plan, beats, script, shot list, five-part prompts, generation with a cost gate, and an export pack with a rough cut and the lahlah-edit.json hand-off for LahLah Video - with mock providers by default, Claude Code as the writer, and the Higgsfield CLI for paid generation. Use for "open LahLah Drama", "run the pipeline in the app", "import my series bible", "export the course CSVs", "make a rough cut", "plan 100 episodes and keep one face", or as the no-credit path in Labs 2 to 5 of Create Micro Drama with AI.
---

# LahLah Drama

LahLah Drama is a small app that runs on your own computer and takes a series from a premise to a rough-cut pack, episode after episode, keeping the same faces and facts. It uses the course's words and rules and writes the course's CSV files, so its output passes the lab checkers.

Source: github.com/alfredang/LahLahDrama (README, 20 Nov 2026). Only what the README marks as verified is described as working below.

## Install

**From source (any Mac or PC with Node.js 20+)** - the route that is tested:
```bash
git clone https://github.com/alfredang/LahLahDrama.git
cd LahLahDrama
npm install
npm start            # opens on http://localhost:4747 (or the next free port)
```
`npm run demo` runs the whole mock pipeline for Episode 1 of the sample in the terminal. `npm test` runs the rule, prompt, continuity, CSV and pipeline tests.

**Desktop app**: installers are built with `npm run dist` into `release/` (Mac arm64 and x64 `.dmg`, Windows `.exe`). They are not on a GitHub release yet, and they are unsigned, so macOS and Windows warn on first open. The Mac arm64 build was run on 20 Nov 2026; the Windows installer was built but not yet run on a Windows computer.

Optional: `ffmpeg` on PATH. With it, mock clips and `rough-cut.mp4` are real MP4 files.

## The pipeline (one series, many episodes)

| Step | You get | Rules it checks as you type |
|---|---|---|
| Series bible | four-part logline, characters (want, obstacle, flaw, look, identity words), locations, format sheet | 35-word logline, three characters, 9:16, 1080x1920, 45 to 180 s, 5 to 100 episodes |
| Season planner | one row per episode: title, hook, turn, cliffhanger, stakes, open question | stakes never fall; no repeated cliffhanger; no fake-out; every episode ends on a question |
| 1 Beats | five timed beats | hook by second 3, no gaps, turn in the first half |
| 2 Script | timed VO, dialogue, SFX, end card | 90 spoken words per 60 s, 12 words a line |
| 3 Shots | shot list with a coverage decision per shot | one character and one action per shot, 10 s at most, readable text forced to coverage = editor |
| 4 Prompts | five-part prompt per generate shot (SHOT TYPE / SUBJECT / ACTION / LIGHTING / STYLE, plus AUDIO and AVOID) | identity words go in word for word; the sheet and backplate are attached every time |
| 5 Generate and log | sheets, backplates, clips, voice lines, the Prompt Log | cost shown and confirmed first; one change per version; one accepted version per shot; a disclosure row |
| 6 Edit list and export | edit decision list and the export pack | every cut has a reason; one continuity fix; captions in the safe zone; 1080x1920 MP4 |

**Continuity** for long series: `continuity.json` keeps what happened, the facts, the open questions and where each character stands. Every writing step for episode N receives the "story so far". Open **Story so far** on any episode to read it.

## Course files go both ways

Import a learner's `series-bible.csv`, `beat-sheet.csv`, `shot-list.csv` or `script.txt` with the Import buttons; export any of them with Export. The exported `shot-list.csv` has exactly the nine course columns. The README states the files it writes pass `format_check.py`, `arc_check.py`, `shot_check.py`, `prompt_log_check.py` and `edit_check.py` (run on 20 Nov 2026 against Episode 1 of the sample). Still run the checker on your own files.

## Providers (Providers and safeguards)

| Step | Provider | State on 20 Nov 2026 (README) |
|---|---|---|
| Writing | Mock writer (rule-passing scaffolding, marked DRAFT: to rewrite) | tested end to end |
| Writing | Claude Code (`claude -p ...`, your own sign-in) | detected; flags checked; no live call made |
| Writing | Codex CLI, Claude API, OpenAI API | written; no live call made (OpenAI model id unverified) |
| Image, video, voice | Mock media (SVG stills, ffmpeg clips with shot numbers and safe-zone bands) | tested end to end |
| Video | Seedance 2.5 on Higgsfield via the Higgsfield CLI (`--mode omni_reference`, 9:16, references attached) | model id, params and cost quotes checked; no job run |
| Image | Higgsfield image (`gpt_image_2_6` by default) | model id and cost quote checked; no job run |
| Voice | Higgsfield voice | not verified |

So: the mock route is what works today. Treat the first real Higgsfield batch as a test and generate ONE shot.

**Set up Higgsfield**: install the Higgsfield CLI, run `higgsfield auth login`, then switch on **Allow paid generation** in the app. The app holds no Higgsfield key. Higgsfield needs PNG, JPG or WebP references: make real sheets before real video (the mock SVG sheets are skipped).

## Safeguards (keep them)

- Paid generation is OFF by default; while it is off, paid providers are not contacted, not even for a quote.
- You see the cost of every batch, job by job, and confirm it. A batch that changes after you looked does not run.
- Caps per run: 12 jobs and 100 credits by default (`LAHLAH_MAX_JOBS_PER_RUN`, `LAHLAH_MAX_CREDITS_PER_RUN`).
- Keys only from the environment or a git-ignored `.env`; never written to a series folder or a log.
- An AI disclosure goes into every export pack and every Prompt Log.
- Fictional people and brands only. The server listens on 127.0.0.1 only.

## The export pack and the hand-off to LahLah Video

`workspace/<series>/episodes/epNN/export/` holds the accepted clips, the voice lines, `edit-decision-list.csv`, `shot-list.csv`, `beat-sheet.csv`, `script.txt`, `prompt-log.csv`, `captions.srt` (import into CapCut), `rough-cut.mp4` (needs ffmpeg; grey cards where the editor still has work), `README.txt`, `AI-DISCLOSURE.txt`, and **`lahlah-edit.json`** (schema `lahlah-edit/1`).

There is no editor inside LahLah Drama: the rough cut is a preview. Finish the episode in:
- **LahLah Video**: File > Open edit... and choose `lahlah-edit.json`, or ask Claude to call the LahLah Video MCP tool `open_handoff` with its path (see micro-drama-edit), or
- **CapCut**: import the clips and `captions.srt`.

## How Claude uses this skill

1. Check the app is running: open http://127.0.0.1:4747 (or start it with `npm start` in the repo).
2. Work through the steps in the browser with the user, or prepare the course CSVs with micro-drama-story and higgsfield-storyboard and import them.
3. Leave providers on mock unless the user has set up Higgsfield and asked for paid generation; then follow the cost gate in the app and say the quote back to the user.
4. Export the pack and hand `lahlah-edit.json` to micro-drama-edit.

## Stops

Paid generation stays off until the user switches it on. Every paid batch needs the app's quote and the user's confirmation.

## Checks

From the lab folder, on the exported files:
```bash
python3 scripts/arc_check.py outputs/series-bible.csv
python3 scripts/shot_check.py outputs/shot-list.csv
python3 scripts/prompt_log_check.py outputs/prompt-log.csv
python3 scripts/edit_check.py outputs/edit-decision-list.csv
```
The mock writer's DRAFT rows are scaffolding, not story: rewrite them before you submit any lab evidence.
