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
      steps=[("user", "Generate one sheet", "Front, three-quarter and profile views, same outfit, plain background."),
             ("image", "Attach it every time", "Use it as the reference or start image for every shot of that character."),
             ("hash", "Repeat four identity words", "Low ponytail, blue shirt, rolled sleeves, silver watch. Never reword them."),
             ("cube", "Lock the place too", "One backplate of the shop, reused, so the room does not change."),
             ("eyecheck", "Compare side by side", "Put each new shot beside the sheet before you accept it.")],
      tip="Higgsfield's video models accept image references and a start image; that is what makes this method work in class.",
      src=_SRC_HF,
      x="Character consistency is where most AI micro dramas break. Generate one character sheet with three views of the same person. Attach that image to every shot of the character. "
        "Repeat the same identity words in every prompt and never reword them. Generate one backplate of the location and reuse it. Then compare each new shot with the sheet before accepting it."),
 dict(k="cards", t="Images First: Sheets, Backplates and Stills", s="Stills are quick to generate and quick to fix. Get them right before you spend on video.", cols=3,
      items=[("Character sheet", "Head and shoulders, three views, even light, no text. It is a reference, not a poster.", "user"),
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
