"""Topic 4 · Generating Assets with AI (LO4). Same spec format as content_t1.py."""
import mock_data as M
from data_labs import LABS

_L4 = LABS[3]
_SHOT1 = next(st["prompt"] for st in _L4["steps"] if st["title"].startswith("Generate Shot 1"))
_SRC_HF = "Higgsfield model catalogue (higgsfield.ai), checked 20 Nov 2026. Models and limits change; check the app on the day."

A = [
 dict(k="statement", big="Yesterday you planned.\nToday every row of the shot list becomes a file.", t="Yesterday you planned. Today every row of the shot list becomes a file.",
      small="Day 1 recap: a Format Sheet, a series bible, a 47-word script and eight shots with coverage decisions. Four of those shots are generated today, "
            "with one character sheet, one backplate and three voices.",
      x="Day 1 produced the plan: the format rules, the series bible, the Episode 1 script and a shot list with a coverage decision for every shot. "
        "Today each planned shot becomes a generated asset, each asset is judged against the script, and the assets are edited into an episode."),
 dict(k="table", t="A Video Prompt Has Five Parts. Write All Five, Every Time.", s="A vague prompt lets the model choose. Five named parts make the choices yours.",
      head=["Part", "It answers", "Shot 1 of The Kueh Heiress"],
      body=[("SHOT TYPE", "How close, what angle, does the camera move?", "Extreme close-up from directly above, static camera, vertical 9:16"),
            ("SUBJECT", "Who or what, with the details that identify them", "A woman's hands with a thin silver watch; a dented vintage biscuit tin"),
            ("ACTION", "ONE thing that happens", "The hands spread the recipe cards apart to show one empty gap"),
            ("LIGHTING", "Where the light comes from and its colour", "One warm tungsten bulb from above, deep teal shadows"),
            ("STYLE", "The look, lens and mood", "Photorealistic drama, shallow depth of field, 35mm film grain, slow and tense")],
      colw=[1.8, 4.4, 5.9],
      tip="Add two more lines when they help: AUDIO (what we hear) and AVOID (readable text, extra people, camera shake).",
      x="A video prompt has five parts: shot type, subject, action, lighting and style. Write all five as labelled lines. Shot type covers framing, angle and camera movement. "
        "Subject names who or what, with identifying details. Action is one thing that happens. Lighting gives the source and colour. Style sets the look. "
        "Two optional lines help: audio, and a list of what to avoid."),
 dict(k="compare", t="Same Shot, Two Prompts", s="Both ask for the opening shot. Only one tells the model what the script needs.",
      left=("Vague", "question", ["'A woman opens an old tin of recipes in a shop, cinematic.'", "The model picks the framing: usually a wide shot", "The model picks the light: usually daylight",
                                  "She may smile; the tin may be new; a second person may appear"]),
      right=("Five-part", "check", ["Extreme close-up from above: we see only hands and tin", "The watch identifies her without a face", "One action: the cards part, the gap shows",
                                    "One bulb, teal shadows: the mood of the whole series"]),
      tip="A good prompt reads like a row of your shot list, because it is one.",
      x="Compare two prompts for the same shot. The vague prompt leaves framing, light, expression and even the number of people to the model. The five-part prompt fixes each of them, "
        "and it reads like a row of the shot list. That is the point of yesterday's planning: the shot list is the prompt, written early."),
 dict(k="flow", t="One Face Across Six Shots: the Character Sheet Method", s="Most AI micro dramas break here. Four habits hold a character together.",
      steps=[("user", "Generate one sheet", "Front without the head, back and a face close-up, one outfit, plain grey."),
             ("image", "Attach it every time", "Use it as the reference or start image for every shot of that character."),
             ("hash", "Repeat four identity words", "Low ponytail, blue shirt, rolled sleeves, silver watch. Never reword them."),
             ("cube", "Lock the place too", "One backplate of the shop, reused, so the room does not change."),
             ("eyecheck", "Compare side by side", "Put each new shot beside the sheet before you accept it.")],
      tip="Higgsfield's video models accept image references and a start image; that is what makes this method work in class.",
      src=_SRC_HF,
      x="Character consistency is where most AI micro dramas break. Generate one character sheet with three panels: the body from the front with the head left out, the body from the back and a close-up of the face. Attach that image to every shot of the character. "
        "Repeat the same identity words in every prompt and never reword them. Generate one backplate of the location and reuse it. Then compare each new shot with the sheet before accepting it."),
 dict(k="cards", t="Images First: Sheets, Backplates and Stills", s="Stills are quick to generate and quick to fix. Get them right before you spend on video.", cols=3,
      items=[("Character sheet", "Front without the head, back, face close-up, even light, no text. It is a reference, not a poster.", "user"),
             ("Backplate", "The empty location at the right time of day. No people, no readable signs, static camera height.", "image"),
             ("Story stills", "A photograph, a prop, a detail. Animate them in the editor with a slow push-in under voice-over.", "camera")],
      tip="Image first, then image-to-video: a still you approve becomes the first frame, so the clip starts where you want it.",
      x="Generate images before video. A character sheet is a plain reference with three views. A backplate is the empty location with no people or readable signs. "
        "Story stills, such as an old photograph, can be animated in the editor with a slow push-in. Starting a video from an approved still gives you control of the first frame."),
]

DISCUSS = dict(k="table", t="Where Does AI Video Break the Illusion?", s="Rank these four flaws from 'viewers forgive it' to 'viewers leave'. Defend your top and bottom choice.",
      head=["Flaw", "What the viewer sees", "Forgive or leave?"],
      body=[("The face drifts", "Mei Lin's jaw and hair change between shot 2 and shot 6", ""),
            ("Garbled text", "The sale notice shows letters that are not words", ""),
            ("Odd hands", "A sixth finger for half a second as the tin opens", ""),
            ("Flat voice", "Ah Ma's voice note sounds read, not felt", "")],
      colw=[2.2, 6.5, 3.4],
      tip="Then decide: which flaw would you fix by regenerating, which by re-planning the shot, and which in the edit?",
      x="Discussion. Rank four common flaws by how much a viewer will forgive: a drifting face, garbled text, odd hands and a flat voice. Then decide how you would fix each: regenerate, re-plan the shot or solve it in the edit.")

DEMO1 = [
 dict(k="prompt", t="Shot 1, Version 1: the Prompt the Trainer Starts With", s="Watch the first result. It will be wrong in at least one way, and that is the lesson.",
      text=_SHOT1, side=[("wand", "Tool", "Higgsfield, image-to-video, 9:16, 5 seconds."), ("eyecheck", "Judge against", "Shot list row 1: ECU, hands and tin, one gap visible, 3 seconds."),
                         ("edit", "Then", "Log the mismatch. Change ONE line. Generate again.")], label="PROMPT  ·  Shot 1, version 1  ·  five parts plus AUDIO and AVOID",
      x="Demonstration. The trainer generates Shot 1 from a five-part prompt and judges the result against row 1 of the shot list. The first result usually hides the gap in the cards, "
        "so the trainer logs the mismatch and changes one line of the prompt."),
 dict(k="table", t="Three Versions, One Change Each: the Prompt Log", s="The log is what you are assessed on. It shows that you refined on purpose, not by luck.",
      head=["Version", "Result against the script", "The ONE change", "Accepted"],
      body=[("1", "Tin opens but the lid hides the cards; gap not visible", "none: first attempt", "no"),
            ("2", "Gap visible; camera angle too low to read the row of cards", "ACTION: lid already off, hands spread the cards", "no"),
            ("3", "Matches the shot list: gap clear in the first second", "SHOT TYPE: from directly above", "yes")],
      colw=[1.1, 5.4, 4.4, 1.2],
      tip="Change one line per attempt. Change three and you will not know which one worked.",
      x="Demonstration, continued. Each attempt is one row in the Prompt Log: the version, how the result compares with the script, the one change made and whether it was accepted. "
        "Version 2 changes the action. Version 3 changes the shot type. Because only one line changes each time, you learn which change fixed the shot."),
]

B = [
 dict(k="cards", t="Voice, Dialogue and Sound: Generate What the Ear Expects", s="Viewers forgive a soft picture sooner than a wrong voice.", cols=4,
      items=[("Voice-over", "The lead's thoughts over a still or an insert. No lip-sync needed, so it is the safest way to deliver lines.", "chat"),
             ("Dialogue", "Short lines, one voice per character, kept the same all series. Put long lines over a reaction shot.", "users"),
             ("Sound effects", "Lid scrape, shutter rattle, phone buzz. Three well-placed effects make a generated room feel real.", "bolt"),
             ("Music and room tone", "A quiet bed under everything; music only where the story turns.", "megaphone")],
      tip="Direct a voice the way you direct an actor: age, mood, pace and accent in square brackets before the line.",
      src=_SRC_HF + " The catalogue lists text-to-speech, music and lip-sync models.",
      x="Sound makes generated pictures believable. Voice-over is the safest way to deliver lines because it needs no lip-sync. Keep dialogue short and give each character one voice for the whole series. "
        "Add a few sound effects on actions, a quiet room tone under everything, and music only where the story turns. Direct each voice with a note on age, mood, pace and accent."),
 dict(k="loop", t="Refine Until It Matches the Script, Then Stop", s="Refinement is a loop with an exit. Three versions, then a decision.",
      steps=[("wand", "Generate", "Run the five-part prompt once."), ("eyecheck", "Judge", "Compare with the shot list row: framing, subject, action, light, length."),
             ("pen", "Change one line", "The part that caused the mismatch, and only that part."), ("clipboard", "Log it", "Version, result, change, accepted or not."),
             ("flag", "Decide", "After three versions: accept, re-plan the shot, or build it in the editor.")],
      tip="A shot that fails three times is usually a planning problem. Go back to the shot list, not to the prompt.",
      x="Refining a prompt is a loop: generate, judge against the shot list, change one line, log it. The loop needs an exit. After three versions, decide: accept the best one, "
        "re-plan the shot so the tool can make it, or build it in the editor. A shot that fails three times is usually asking for something the tool cannot do."),
 dict(k="table", t="Rights, Likeness and Disclosure: Decide Before You Generate", s="Three questions for every asset. The platform rules are quoted from their help pages.",
      head=["Question", "The rule", "In this course"],
      body=[("Whose face and voice?", "Do not generate a real person's likeness or clone a real voice without written consent.", "All characters are fictional; voices are stock, not cloned"),
            ("Whose marks?", "No real brands, logos, shop signs or copyrighted characters.", "Ondeh Days and KuehLab are invented"),
            ("Must I label it? TikTok", "Creators must label AI-generated content that contains realistic images, audio or video.", "AI-generated label on"),
            ("Must I label it? YouTube", "Disclose AI-generated or altered content that seems realistic, for example a realistic scene that did not occur.", "Altered-content box ticked"),
            ("May I use it commercially?", "It depends on the tool's terms and your plan. Read them before client work.", "Check with your trainer and the tool's terms")],
      colw=[2.6, 5.8, 3.7],
      src="TikTok Support: AI-generated content · YouTube Help: Disclosing use of GenAI content (both checked 20 Nov 2026). This slide is not legal advice.",
      x="Ask three questions before generating any asset. Whose face and voice is this? Never use a real person's likeness or voice without written consent. Whose marks are these? "
        "Use no real brands or logos. Must I label it? TikTok requires a label on realistic AI-generated content, and YouTube requires disclosure of realistic altered or synthetic content. "
        "Finally, check the tool's terms for commercial use before working for a client."),
]

DEMO2 = [
 dict(k="prompt", t="One Voice Line, One Room Tone and the Disclosure Row", s="Your trainer directs Ah Ma's voice note, then fills in the last row of the Prompt Log.",
      text="[Ah Ma, voice note. Elderly woman, warm, slightly breathless, Singapore English, slow.]\n"
           "Mei Mei, if you are hearing this, the tin is yours now. One thing. Don't trust Vivian...\n\n"
           "ROOM TONE: quiet shop interior at night, faint refrigerator hum, distant traffic, 30 seconds, no music.\n\n"
           "DISCLOSURE ROW: All video, images and voices in Episode 1 are AI-generated. AI label ON for TikTok, Reels and Shorts; "
           "caption states 'AI-generated fiction'. No real person, brand or cloned voice.",
      side=[("chat", "Direct the voice", "Age, mood, pace and accent before the line."), ("megaphone", "Room tone", "One bed for the whole episode."),
            ("shield", "Disclosure", "Written now, used when you publish in Lab 6.")], label="VOICE  ·  SOUND  ·  DISCLOSURE",
      x="Demonstration. The trainer generates Ah Ma's voice note with a direction for age, mood, pace and accent, then a room tone for the shop, and fills in the disclosure row of the Prompt Log: "
        "what is AI-generated and which labels will be switched on at publishing."),
]

DEBRIEF = dict(k="cards", t="Lab 4 Debrief: Your Worst First Result", s="Show the class one failed first attempt and the single change that fixed it.", cols=3, dark=True,
      items=[("What went wrong?", "Show version 1 beside the shot list row. Name the mismatch in five words.", "alert"),
             ("What did you change?", "Read out the one line you rewrote.", "pen"),
             ("What would you re-plan?", "Name one shot you would rewrite in the shot list rather than prompt again.", "route")],
      x="Discussion. Each volunteer shows a failed first result, the one line they changed and its effect, and names one shot they would re-plan instead of prompting again.")

# ====================================================================== v2.0 additions (28 Nov 2026): sheets, cinematic prompts, Claude + Higgsfield
def _after(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title)
    lst[i + 1:i + 1] = list(specs)

POLL = ("Mei Lin's Face Changes Between Shot 2 and Shot 3. What Do Viewers Do?",
        ["Nothing. Nobody notices", "They notice, but keep watching", "They stop believing and swipe", "They comment 'AI' and keep watching"],
        "Faces changing between scenes is one of the biggest problems in AI micro drama. Today's first fix is the character sheet.")

_after(A, "One Face Across Six Shots: the Character Sheet Method",
 dict(k="charsheet", t="The Character Sheet: Front Without the Head, Back, Face Close-Up",
      s="One image per character, on plain grey. The video model takes the outfit from the body and the face from one place only.",
      notes_=[("Leave the head off the front", "If two panels show a face, the model may use one in one shot and the other in the next. One face reference, one face."),
              ("Back view, same outfit", "Shots from behind and over the shoulder stay true to the clothes, the hair and the ponytail."),
              ("Face close-up on the right", "Made first as its own picture (MeiLinFace), then combined with the outfit into MeiLinSheet.")],
      tip="Plain grey background, not white or black. A flashback look is a second sheet edited from the first: change the clothes, keep the face.",
      x="A character sheet is one image with three panels on a plain grey background: the full body from the front with the head left out, the full body from the back, and "
        "a close-up of the face. The front panel has no head on purpose: if the sheet showed two faces, the video model might copy one in one shot and the other in the next. "
        "Make the face first as its own picture, then combine it with the outfit. For a second look, such as a flashback outfit or hair let down, edit the approved sheet and "
        "keep the face the same."),
 dict(k="cards", t="Props and Places Get Sheets Too", s="If it shows up twice, it gets a sheet. Every sheet gets a name you reuse.", cols=3,
      items=[("Props: every angle, every state", "TinSheet shows the tin closed, open, with the gap in the cards, and the torn half card.", "box"),
             ("Small details: their own close-up", "Mei Lin's silver watch or Vivian's jade bangle, attached with the sheet.", "search"),
             ("Places: empty, three-quarter view", "ShopNight: counter, mosaic floor, one bulb. No people; they come from their own sheets.", "store"),
             ("Name each reference once", "MeiLinFace, MeiLinSheet, TinSheet, ShopNight. The same name in every prompt.", "file"),
             ("Attach in a fixed order", "Location, then people, then props, and the prompt numbers them in that order.", "list"),
             ("Log every sheet", "Each sheet is a row in the Prompt Log, with its prompt and the version you accepted.", "check")],
      tip="A straight-on room looks good once. A three-quarter view shows more of the layout, so the model guesses less when the camera angle changes.",
      x="Anything that appears in more than one shot gets its own reference picture. A prop sheet shows the object from every angle and in every state it appears in, such as "
        "the tin closed, open and with the missing card. Small details get a separate close-up. Locations are generated empty, in a three-quarter view that shows more of the "
        "layout, because the people come from their own sheets. Give each reference one name and attach them in the same order every time."))

_after(B, "Voice, Dialogue and Sound: Generate What the Ear Expects",
 dict(k="table", t="Cinematic Prompting: Beyond the Five Parts", s="Keep the five-part prompt. Add these lines when the shot has people, speech or a move.",
      head=["Add", "What it does", "Example for Episode 1"],
      body=[("REFERENCES", "Numbers the attached sheets in order", "Image 1 ShopNight, Image 2 MeiLinSheet, Image 3 TinSheet"),
            ("CAST", "Names everyone, then closes the door", "Mei Lin, and nobody else"),
            ("CAMERA", "One move, one lens", "Slow push-in, 50mm, ends on her eyes"),
            ("DIALOGUE", "Exact words, and when they end", "'I can fix this.' Spoken in English exactly as written; ends 2 s before the clip ends"),
            ("VOICE", "The voice card, pushed for the emotion", "Quick, flat Singapore English, quieter than usual, holding back tears"),
            ("FILM LOOK", "The same line in every prompt of the series", "Warm tungsten key, teal shadows, 35mm grain, shallow depth of field")],
      colw=[2.0, 4.0, 6.1],
      tip="End every spoken line two to three seconds before the clip ends. The silence lets clips join cleanly in the edit.",
      x="The five-part prompt (shot type, subject, action, lighting, style) stays the core of every video prompt. For cinematic shots with people and speech, add six lines: "
        "the references in the order they are attached, the cast closed with 'and nobody else', one camera move with a lens, the exact dialogue with when it ends, the character's "
        "voice card adjusted for the emotion, and one film look repeated in every prompt of the series so every shot looks like the same show."),
 dict(k="video", t="Claude Plans, Higgsfield Shoots: One Chat From Story to Episode", url="https://youtu.be/pZHpPONR-Cw",
      s="With the Higgsfield connector, Claude builds a 90-second episode in one conversation. Your taste still decides what is kept.",
      points=[("Connect once", "Claude → Connectors → add Higgsfield, sign in, approve. Claude can now call every Higgsfield model."),
              ("Plan, then approve", "Claude writes the clip-by-clip plan and asks before it spends any credit."),
              ("Fewer, longer takes", "Too many short clips feel disconnected; extend each clip so scenes flow."),
              ("Fix in plain words", "'Add a clear head shake before she stops talking.' Claude edits only that clip.")],
      tip="Claude is quick with ideas; it lacks your taste. Change the plan before you approve it: fewer clips, more camera movement.",
      src="Mira AI, 'The Only AI Micro Drama Tutorial You Need', YouTube, 17 Nov 2026",
      x="Connected to Higgsfield through its MCP connector, Claude can build a whole episode in one chat: a plan approved before any credit is spent, reference sheets, key frames, "
        "a first 30-second clip that sets the look and the voices, the rest of the episode, and fixes requested in plain language. Human taste still decides the result: fewer and "
        "longer takes rather than many short clips, more camera movement, and real text on any page the camera sees."),
 dict(k="flow", t="The Claude + Higgsfield Workflow Has Two Stops", s="Claude does the heavy work. You decide at the two points where money is at risk.",
      steps=[("file", "Plan", "The skill reads the show brief, the bible and the show notes, and writes the episode plan."),
             ("user", "Sheets", "Characters, props and places, each checked and named."),
             ("eyecheck", "STOP 1: storyboard", "Cheap stills of every shot. You check every face against the sheets."),
             ("coins", "STOP 2: price", "Claude shows the cost of the clips. Nothing is made until you say yes."),
             ("video", "Clips, then the final", "480p drafts first; upscale the takes you keep. Log every version.")],
      tip="Test the first 30 seconds before the rest: it sets the look and every character's voice. A wrong voice there repeats in every clip after it.",
      x="With the Higgsfield connector, Claude can run the whole pipeline in one conversation, guided by the course skills in labs/skills/. Two stops keep you in charge: the "
        "storyboard review, where every face is checked against the sheets while fixing costs cents, and the price check, where Claude shows the cost of the clips and waits for "
        "your approval. Generate the first 30 seconds as a test, use 480p drafts, and upscale only the takes you keep."))

_after(DEMO2, "One Voice Line, One Room Tone and the Disclosure Row",
 dict(k="shot", t="LahLah Drama: the Whole Pipeline in One App, With the Course's Rules", path="lahlah-drama-season.png",
      s="The free companion app checks every step against the course rules and writes the Prompt Log for you.",
      steps=[("Bible and season", "Logline, characters, six episodes; stakes that fall are flagged as you type."),
             ("Beats, script, shots", "Hook by second 3, 90 words a minute, one action per shot."),
             ("Prompts and log", "Five-part prompts with the identity words added by code; every version logged."),
             ("Export pack", "Course CSVs, captions, a rough cut and lahlah-edit.json for LahLah Video.")],
      label="LahLah Drama · the Season planner for The Kueh Heiress · mock providers need no key and no credits",
      x="LahLah Drama is the course's companion app. It runs on your own computer and takes a series from a one-sentence premise to a rough-cut pack, episode after episode, "
        "with the course's rules checked at every step. Its mock providers run the whole pipeline with no key and no credits; with the Higgsfield command-line tool and paid "
        "generation switched on, it sends the same five-part prompts to Higgsfield and shows the cost first."))

QUIZ = [
 ("Why does the front panel of a character sheet have no head?",
  ["To save credits", "So the model has only one face to copy: the close-up", "Because heads are hard to generate", "To leave room for the name"], 1,
  "Two faces on one sheet let the model pick a different one in different shots. One face reference keeps the character the same."),
 ("The tin appears in four shots: closed, open, with a gap, and with a torn card. What do you make?",
  ["Nothing: describe it in each prompt", "One prop sheet that shows every angle and every state", "Four separate videos", "A location sheet"], 1,
  "If it shows up twice, it gets a sheet, with every state it is seen in."),
 ("When may Claude generate the clips?",
  ["As soon as the script is written", "After you have checked the storyboard and approved the price", "Whenever credits are available", "Only at 1080p"], 1,
  "Two stops: check the storyboard while fixing costs cents, then approve the price. Nothing paid is made before both."),
]

# v2.0 recap poll (house rule, v59 reference deck): a live survey question replaces the clickable MCQ; QUIZ stays as the trainer's recap notes and the LG self-check
RECAP = ('What Broke First When You Generated Your Shots?', ['The face changed between shots', 'The prop changed state', 'The voice did not fit the character', 'A stranger walked into the frame'])
