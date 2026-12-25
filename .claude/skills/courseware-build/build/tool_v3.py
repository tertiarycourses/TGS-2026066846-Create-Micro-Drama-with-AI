"""What differs in this edition's version 3 slides and labs: the video tool. Main edition (Higgsfield)."""
import mock_data as M  # noqa: F401  (keeps the import order of the content modules)

DEMO_PROMPT = ("Attach the two pictures first: the character sheet, then the empty lobby.\n"
 "REFERENCES: Image 1 is the woman, Image 2 is the lobby.\n"
 "SHOT TYPE: medium close-up, slow push-in, vertical 9:16, face in the upper third.\n"
 "SUBJECT: the same woman as Image 1: sleek high bun, emerald green blazer, gold hoop earrings. Coffee on her left sleeve.\n"
 "ACTION: she pulls the stained sleeve away and looks down at someone below the frame.\n"
 "LIGHTING: soft morning daylight from tall windows on the left, warm ceiling glow.\n"
 "STYLE: photorealistic drama, natural skin, shallow depth of field, muted colours.\n"
 "CAST: Rachel, and nobody else.\n"
 "DIALOGUE: 'Do you know what this jacket cost?' Spoken in English exactly as written; ends 2 seconds before the clip ends.\n"
 "AUDIO: quiet lobby, a cup rolling on stone, no music.\n"
 "AVOID: readable text, logos, distorted hands, camera shake, looking into the lens.")

TOOL = dict(
 id="higgsfield", name="Higgsfield", made_with="Higgsfield", writer="your AI assistant", clip_note="4 seconds or longer",
 demo_prompt=DEMO_PROMPT,
 tools_short={3: "Your AI assistant · LahLah Drama · a spreadsheet", 4: "LahLah Drama for the prompts · Higgsfield for image, video, voice · a spreadsheet", 6: "Your AI assistant · LahLah Video · a spreadsheet"},
 admin_film="Higgsfield makes the character sheets, the clips and the voices from those prompts.",
 admin_sub="Higgsfield clips cost credits. Your trainer confirms the class plan before Lab 4.",
 admin_notes="Check before Day 1 that every learner can sign in to an AI assistant, and before Day 2 to Higgsfield. Confirm the class plan or credits for Lab 4 and tell learners how many versions they may make. "
   "In the course test on 24 December 2026, four clips of 4, 7, 8 and 10 seconds at 480p cost 87 credits in total on the trainer's account, and each took about 90 seconds to make. Prices change: read the quote on screen.",
 account_t="Higgsfield account", account_d="higgsfield.ai, in the browser. Your trainer confirms the class plan. Sign in once before Day 2.",
 demo_before="Attach both pictures. Read the price. Make one clip, at 480p.",
 demo_x="In Higgsfield, choose video, 9:16 and 480p, attach the character sheet and the empty lobby, paste the prompt, read the price and make one clip. The line is in the prompt because the video model can speak it. "
        "Listen to it: if the voice is wrong, make the line as a separate voice file and lay it in during the edit.",
 film=dict(t="Save One ZIP, Then Film in Higgsfield", path="hf-pack.png",
   s="LahLah Drama packs one prompt per clip with the pictures it needs. You attach, paste and press Generate.",
   steps=[("Export, step 2, Save the Muse ZIP", "The button says Muse. The same prompts and pictures work in Higgsfield."),
          ("Unzip it and open prompts.txt", "Each block names its clip, its length and its pictures."),
          ("In Higgsfield: video, 9:16, 480p", "Attach the pictures, paste the block, read the price, generate."),
          ("Save each clip by its name", "The name is at the top of each block: ep01-shot-02.mp4.")],
   label="Inside the ZIP · prompts.txt for The Last Cup, Shot 2, and the three pictures it names",
   x="Demonstration. In LahLah Drama press Export and save the ZIP in step 2. The button is named after Meta Muse, but the prompts and pictures inside work in Higgsfield too. Unzip it and open prompts.txt: each block names the clip, its length and the pictures to attach. "
     "In Higgsfield choose video, 9:16 and 480p for a draft, attach the pictures, paste the block, read the price and generate. Prefer one conversation? In Claude with the Higgsfield connector, attach prompts.txt and the pictures and ask for a price before anything is made. "
     "Save each clip under the name in its block."),
 results=dict(t="Same Sheet, Same Look Words: Three Clips from the Course Test", s="All three were filmed on Higgsfield from the prompts LahLah Drama wrote. Read them the way an editor would.",
   items=[("hf-frame-01.jpg", "Shot 1 · hands only", "Right tin, right mood. But her watch has a mesh strap."),
          ("hf-frame-02.jpg", "Shot 2 · with her sheet", "Hair, shirt and shop as planned. The watch has a link strap."),
          ("hf-frame-06.jpg", "Shot 6 · with her sheet", "The same woman as Shot 2. The tin she should look at is missing.")],
   tip="Small props drift first. Give the watch its own close-up picture, then film Shot 1 again.",
   src="Course test on Higgsfield (Seedance 2.5, 480p), 24 Dec 2026. All people are AI-generated.",
   x="Demonstration. Three frames from the course test on Higgsfield, filmed from the prompts that LahLah Drama wrote. Shots 2 and 6 had Mei Lin's character sheet attached, and she is clearly the same person in both. "
     "Now look at the small things. The watch in Shot 1 has a mesh strap and the watch in Shot 2 has a link strap. In Shot 6 she looks at the paper, but the tin the shot list asks for is not in the frame. "
     "Small props drift first, so the watch needs its own reference picture, and the action line of Shot 6 needs one change."),
 edit_table=dict(k="table", t="Three Ways to Edit the Same Episode", s="Start with LahLah Video. The other two are there when you need them.",
   head=["Route", "What you do", "Best for"],
   body=[("LahLah Video (the course route)", "Press one button in LahLah Drama; the clips, captions and end card arrive in order. You trim, mix and finish", "Every learner. The labs and the Practical Exam show this route"),
         ("CapCut, by hand", "Import the clips and voice files, build the 9:16 timeline yourself, add captions, mix and export", "Anyone who already knows CapCut or cannot install LahLah Video"),
         ("Entirely in Claude", "Claude edits through Higgsfield's editing workflows or ffmpeg from your edit decision list: describe the change in plain words", "Fixes and new versions. You still check every cut")],
   colw=[3.0, 5.6, 3.5],
   tip="Whatever the route, the edit decision list records every cut and its reason. The checker reads the list, not the tool.",
   x="Three routes lead to the same episode. The course route is LahLah Video, the free course editor: one button in LahLah Drama sends the clips, the captions and the end card to the timeline in order, and you do the editing. "
     "CapCut is a good second choice if you know it already; you build the timeline by hand. Or stay in Claude, which edits through Higgsfield's editing workflows or ffmpeg from plain-language instructions. In every route you check each cut."),
)
TOOL["lab5_tools"] = " or Claude with the micro-drama-edit skill"
TOOL["lab4_start"] = dict(
 body="In LahLah Drama open Prompts and press Rebuild from the shot list. Read the draft for each shot. Then press Export, stay on Meta Muse in step 2, press Save the Muse ZIP and unzip it. "
      "The button is named after Muse, but the pack works in Higgsfield too: prompts.txt holds one prompt per clip with its file name. The prompts say which pictures are still missing: you make those next.",
 expect="A folder with prompts.txt, and one prompt for every shot marked 'generate'. Compare the Shot 1 prompt with the one in the step below: which lines are the same?")

# --- version 4 (three topics) ---
TOOL["tools_short"].update({3: 'Your AI assistant · Higgsfield for the pictures · LahLah Drama · a spreadsheet', 4: "Higgsfield for video and voice · LahLah Drama's pack · a spreadsheet"})
TOOL.update(lab3_tools='LahLah Drama for the script, shots, prompts and pack · your AI assistant to draft the script · Higgsfield (higgsfield.ai) to draw the sheets (or Claude with the higgsfield-reference-sheets skill) · a spreadsheet',
 lab3_signin='Sign in to Higgsfield today: you draw your sheets in it. Your trainer tells you which plan or class credits to use. Read the price before each picture.',
 lab4_signin='Stay signed in to Higgsfield and find the sheets you made in Lab 3. Your trainer tells you which plan or class credits to use for the clips.',
 lab4_scenario='Your Pre-Production Pack is locked. Today Higgsfield films it. You attach the character set and the location set, paste one prompt per shot, judge each clip against its row, change one thing and log it. Then you make the voice lines.',
 lab4_start=dict(body='In LahLah Drama open Film the shots, under 2 Production. Choose Higgsfield, press Download everything for Higgsfield and unzip the file. START-HERE.txt says what to do, prompts-ep01.txt holds one prompt per clip with its file name, and the pictures sit in character-set and location-set. Put TinSheet in the same folder.',
  expect='One folder with every prompt, the character set and the location set. No prompt says a picture is missing. If one does, go back to that shot before you spend a credit on it.'))
