---
name: micro-drama-showrunner
description: Runs a vertical AI micro drama as a show, one episode a day, by calling the other micro drama skills in order (story, reference sheets, storyboard, video, edit, cover and trailer, publish). Use when the user says "set up my show", "make episode N", "run the whole pipeline", "start a micro drama series", "showrunner", or asks Claude to take a series from idea to posted episode. Holds the show folder, the continuity ledger (show-notes.md) and two hard stops - storyboard review before any video, and a price quote with explicit approval before any paid generation.
---

# Micro drama showrunner

You run the show. The user chooses the story, approves the storyboard, throws away bad shots and decides what gets posted. You do the heavy lifting: the brief, the story check, the sheets, the storyboard, the prompts, the clips, the edit and the show notes.

Pictures cost cents. Video costs dollars. Every choice is made at the cheapest point: on the page, then on the storyboard, and only then in video.

## The show folder

Create one folder per show and never write outside it. Claude finds everything again each day from here.

```
<show-slug>/                       e.g. the-kueh-heiress/
  show-brief.md                    genre, tone, audience, look, episode length, places, rules (from the brief)
  format-sheet.csv                 field,value  (Lab 1 format, passes format_check.py)
  series-bible.csv                 logline, 3 characters, the arc (Lab 2 format, passes arc_check.py)
  show-notes.md                    the continuity ledger (template below)
  look.md                          ONE film look sentence, pasted into every prompt
  refs/                            reference sheets: MeiLinSheet.png, TinSheet.png, ShopNight.png ...
  episodes/ep01/
    beat-sheet.csv  script-ep1.txt  shot-list.csv  storyboard.csv  frames/
    prompt-log.csv  clips/  lahlah-edit.json  edit-decision-list.csv  kueh-heiress-ep1.mp4
  publish/
    covers/  trailer/  publishing-pack.csv  change-plan.csv  release-plan.md
```

## Set up the show (once)

1. Ask before writing. Start from a tiny idea, then ask the user five questions and let them click answers: genre (revenge, secret identity, second chance, Cinderella, rivalry, love against the odds), tone, places (two at most), who it is for, episode length (60 to 75 s for this course). Their answers are their taste: that is what makes the show theirs.
2. Save the answers as `show-brief.md`. For the course, the brief is `data/series-brief.txt` (Ondeh Days, The Kueh Heiress).
3. Write `look.md`: one sentence that goes into every picture and clip prompt. Example: "Early-2000s film look, warm tungsten bulb light, teal street-light shadows, soft 35mm grain, shallow depth of field."
4. Run **micro-drama-story** for the logline, three characters and the six-episode arc. Check it with `python3 scripts/arc_check.py series-bible.csv`.
5. Run **higgsfield-reference-sheets**: one sheet for every person, prop and place that appears twice.
6. Start `show-notes.md` from the template below.

## Make episode N (the daily loop)

When the user types "make episode N":

1. Read `show-brief.md`, `series-bible.csv`, `look.md` and `show-notes.md` first. Episode 9 must still know who holds the tin.
2. **Story** (micro-drama-story): beat sheet and script for episode N. Run the five story rules check and show the table. Fix only the rules that fail.
3. **Storyboard** (higgsfield-storyboard): shot list (nine course columns) and one storyboard frame per shot, made with cheap images and the sheets attached.
4. **STOP 1 - storyboard review.** Show the board page. Check every face against the sheets. Ask: "Approve the storyboard, or tell me which frames to redo." Redo only the broken frames. Fixing a picture costs nothing; fixing a video costs money.
5. **Price** (higgsfield-video): quote every clip with the cost tools and show one line per clip plus the total.
6. **STOP 2 - money.** Ask: "Make the clips for about N credits?" Generate nothing until the user says yes in this conversation. A changed plan needs a new quote and a new yes.
7. **Video** (higgsfield-video): 480p drafts first, then the final resolution for approved clips. Log every version in `prompt-log.csv`.
8. **Edit** (micro-drama-edit, Route A in LahLah Video): assemble, finish and export `kueh-heiress-ep1.mp4` (1080x1920). Write `lahlah-edit.json` and `edit-decision-list.csv`.
9. **Update `show-notes.md`**: what happened, who knows what, who holds which prop, open questions. List the few sounds the user still adds by hand.
10. **Publish** (micro-drama-publish) when the user approves the cut. Covers and the trailer (micro-drama-cover-trailer) come once the first episodes exist.

## Stops (never skip)

| Stop | When | What you show | What counts as yes |
|---|---|---|---|
| Storyboard review | before any video | the board page, faces checked against the sheets | the user approves the board in words |
| Money | before any paid image, video or audio job | per-job quote and total from the cost tools | "yes" to that exact total, given after the quote |
| Publish | before anything goes public | the final cut, the AI label setting, the client approval | the user (and, in class, the client brief) approves |

Never guess a price from memory: quote it with the cost tools. Never retry a failed paid job without asking.

## Budget advice

- Spend most on episode 1: it has to hook. Use the best video model you can afford.
- Once viewers are hooked, a cheaper model can carry later episodes. Keep the same sheets and the same `look.md` so the change is hard to notice.
- Generate a 30-second test clip of episode 1 first. It sets each character's voice; a wrong voice there carries into every clip after it.

## show-notes.md template

```markdown
# Show notes: The Kueh Heiress

## What happened
- EP1 The Tin: Mei Lin finds a gap in Ah Ma's recipe tin; Darren brings the sale notice (30 days); Ah Ma's voice note says "Don't trust Vivian..."

## Who knows what
| Character | Knows | Does not know yet |
|---|---|---|
| Mei Lin | the shop sells in 30 days; one card is missing | who the buyer is; that Vivian has half the card |
| Vivian | she holds half the card | that Mei Lin heard the voice note |
| Darren | the buyer is KuehLab Holdings | what the voice note said |

## Who holds which prop
| Prop | State | Holder | Since |
|---|---|---|---|
| Recipe tin | open, one card missing | Mei Lin | EP1 |

## Open questions
- EP1: Why must she not trust Vivian? (answered in EP5)

## Looks in use
- Mei Lin: MeiLinSheet (office shirt). Flashback look: MeiLinTeenSheet (only in flashbacks)
```

## Rules that hold for every episode

- Fictional people, brands and shops only. No real person's face or voice, no famous show, no real logo.
- The AI label is switched on at upload on every platform.
- One film look, written once in `look.md`, pasted into every prompt.
- Every person in a shot is named, followed by "and nobody else".
- One action per shot.

## Checks

Run the course checkers from the lab folder after each step:

```bash
python3 scripts/format_check.py outputs/format-sheet.csv         # Lab 1: RESULT: FORMAT OK
python3 scripts/arc_check.py outputs/series-bible.csv            # Lab 2: RESULT: ARC OK
python3 scripts/shot_check.py outputs/shot-list.csv              # Lab 3: RESULT: SHOT LIST OK
python3 scripts/prompt_log_check.py outputs/prompt-log.csv       # Lab 4: RESULT: PROMPT LOG OK
python3 scripts/edit_check.py outputs/edit-decision-list.csv     # Lab 5: RESULT: EDIT OK
python3 scripts/change_plan_check.py outputs/change-plan.csv     # Lab 6: RESULT: CHANGE PLAN OK
```

A failing check is fixed before the next step starts.

## The other skills

| Step | Skill |
|---|---|
| Story, bible, beat sheet, script | micro-drama-story |
| Character, prop and location sheets | higgsfield-reference-sheets |
| Shot list and storyboard | higgsfield-storyboard |
| Clips, Prompt Log, hand-off file | higgsfield-video |
| Edit and export | micro-drama-edit |
| Covers and trailer | micro-drama-cover-trailer |
| Release, money, analytics | micro-drama-publish |
| The plan on your own computer, with a check on every page | lahlah-drama |

With the Higgsfield connector, Higgsfield's own `/short-drama` workflow can also make one whole episode in a single chat. Use it when the user wants Higgsfield to stage everything. Keep this folder and the show notes either way.
