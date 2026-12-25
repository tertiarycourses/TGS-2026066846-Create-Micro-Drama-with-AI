# Micro drama skills for Claude

Nine Claude skills that carry the course method into your own work: write the story, build the reference sheets, storyboard, generate on Higgsfield, edit, design the covers and trailer, and publish. Each skill is a folder with a `SKILL.md` that Claude reads when your request matches it. You do not have to name the skill: ask for the job ("storyboard episode 1") and Claude picks it up.

| Skill | What it does | Lab |
|---|---|---|
| `micro-drama-showrunner` | Runs the show: the show folder, the continuity notes, "make episode N" every day, and two hard stops (storyboard review, price approval) | all |
| `micro-drama-story` | Logline, tropes, three characters with a signature detail and a voice card, the six-episode arc, hook / context / escalation / cliffhanger, the five story rules check | Lab 2, Lab 3 |
| `higgsfield-storyboard` | The nine-column shot list, camera angles and moves, one cheap still per shot, the board page, review before any video | Lab 3 |
| `higgsfield-reference-sheets` | Character sheets (front with the head left out, back, face close-up on grey), looks, prop sheets with every state, empty location plates | Lab 3 |
| `higgsfield-video` | Seedance 2.5 clips with five-part prompts plus cast, exact lines and voice cards; drafts before finals; fix only what is broken; Prompt Log; the lahlah-edit.json hand-off | Lab 4 |
| `micro-drama-edit` | LahLah Video (Claude can drive it), CapCut or all in Claude; the cinematic finish: freeze-frame cliffhanger, name cards, captions above the buttons, white-flash flashbacks, music under the voices | Lab 5 |
| `micro-drama-cover-trailer` | Covers in 3:4 and 9:16 (with and without the title) and a 60 to 90 second trailer that ends on a motion poster | Lab 6 |
| `micro-drama-publish` | Release plan, the AI label, free teaser then paid, the publishing pack, reading retention and deciding the next change | Lab 6 |
| `lahlah-drama` | Plan the series in the LahLah Drama app, save the prompts and pictures for filming, add the clips back and send the episode to LahLah Video | Labs 2 to 5 |

Every skill writes the course's own CSV files with the course headers, so the lab checkers in each lab's `scripts/` folder still apply.

## Install

### Claude Code
Copy the folders you want into your skills folder, then restart Claude Code:
```bash
mkdir -p ~/.claude/skills
cp -R labs/skills/micro-drama-* labs/skills/higgsfield-* labs/skills/lahlah-drama ~/.claude/skills/
```
Or copy them into a project's own `.claude/skills/` folder so they load only in that project.

### Claude.ai or Claude Desktop
Each skill is also zipped in `labs/skills/zips/`. Open Settings > Capabilities > Skills, choose Upload skill, and upload one zip at a time. Skills need code execution to be switched on.

## Connect Higgsfield to Claude

The Higgsfield skills work best when Claude can call Higgsfield directly.

- **Claude.ai / Claude Desktop**: Settings > Connectors > add Higgsfield, sign in to your Higgsfield account and approve the permissions.
- **Claude Code**: add the Higgsfield MCP server (see Higgsfield's own instructions), then sign in when asked.

Claude then shows you each price before it spends credits, and waits for your yes. Without the connector, every skill still gives you the prompts to paste into higgsfield.ai yourself.

## Connect LahLah Video (optional)

So Claude can open the hand-off file and edit the timeline while you watch:
```bash
claude mcp add lahlah-video -- npx -y https://github.com/alfredang/LahLahVideo/releases/latest/download/lahlah-video-mcp.tgz
```
Claude Desktop: install `lahlah-video.mcpb` from the LahLah Video releases page. In the app, turn on Settings > API > Allow API control.

## House rules every skill keeps

- Fictional people, brands and shops only. No real faces, cloned voices or famous shows.
- The AI label goes on at upload.
- Nothing paid is generated without a quote and your yes. Nothing is published without your approval.
