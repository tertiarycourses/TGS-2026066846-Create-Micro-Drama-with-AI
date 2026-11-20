"""Topic 3 · Scripting and Shot Planning (LO3). Same spec format as content_t1.py."""
import mock_data as M

_SH = M.SHOTS
def _frames(rows):
    return [(f"SHOT {n} · {a}–{b}s", fr if fr in ("ECU", "CU", "MCU", "MS") else "insert", act[0].upper() + act[1:], cov) for n, a, b, fr, subj, act, loc, snd, cov in rows]

A = [
 dict(k="compare", t="Dialogue at Speed: Say Less Than the Picture", s="At 60 seconds you can afford about 90 spoken words. Every one must move the story or reveal a person.",
      left=("Too slow (41 words)", "pause", ["'This tin belonged to my grandmother, who started this shop in 1978.'", "'She kept all her recipes in it, and now that she has passed away it belongs to me.'",
                                           "'But it looks like one of the recipe cards is missing.'"]),
      right=("At speed (15 words)", "bolt", ["PICTURE: hands open the tin; one gap in the cards", "'Ah Ma left me forty-one recipes.'", "'The one that paid for this shop is gone.'"]),
      tip="The picture carries who, where and what. The line carries what the picture cannot: why it matters.",
      x="Dialogue in micro drama has no time to explain. A 60-second episode holds about 90 spoken words. Let the picture show who, where and what, and use the line for what a "
        "picture cannot show: why it matters. The slow version tells us three things we can already see. The fast version says only what is new."),
 dict(k="cards", t="Five Rules for Lines That Carry Story", s="Read every line aloud against a stopwatch. Then apply these in order.", cols=3,
      items=[("Twelve words or fewer", "A longer line outlasts its shot and is hard to lip-sync.", "hash"),
             ("Never describe the picture", "If we can see it, do not say it. Cut the line or change it.", "eye"),
             ("Each line does one job", "Move the plot, or reveal the speaker. Not both, not neither.", "target"),
             ("Enter late, leave early", "Start the scene after the greeting. End it before the goodbye.", "clock"),
             ("End on the unfinished", "The last line of an episode is cut off or asks. 'Don't trust Vivian...'", "bolt"),
             ("Sound like someone", "Singapore English is welcome. One 'lah' in the right mouth says more than a paragraph.", "chat")],
      x="Five rules make lines carry story at speed. Keep each line to twelve words or fewer. Never say what the picture shows. Give each line one job: plot or character. "
        "Enter the scene late and leave early. End the episode on a line that is cut off or asks a question. And let people sound like themselves."),
 dict(k="table", t="The Beat Sheet: Your Episode on One Page", s="Five rows, timed to the second. If it does not fit this table, it does not fit the episode.",
      head=["Beat", "Seconds", "What happens", "Purpose"],
      body=[(b.upper(), f"{a}–{c}", w, p) for b, a, c, w, p in M.BEATS1], colw=[1.7, 1.2, 5.6, 3.6],
      tip="The turn begins between second 20 and 30 in a 60-second episode. Later than that and the middle sags; you will see it in the retention curve.",
      x="A beat sheet is the episode on one page: five beats with start and end times, what happens in each and what the beat is for. Time it before you write dialogue. "
        "In a 60-second episode the hook takes three seconds, the turn lands near the middle and the cliffhanger takes the last five to eight seconds."),
 dict(k="flow", t="Scene Breakdown: From One Arc Row to a Script", s="The same four moves turn any row of your series bible into a shootable episode.",
      steps=[("route", "Arc row", "Hook, turn, cliffhanger and the open question, from the bible."),
             ("clock", "Beat sheet", "Five timed beats that add up to the episode length."),
             ("pen", "Script", "Time, line, speaker. Ninety words. Then cut a third."),
             ("camera", "Shot list", "One row per shot, each with a coverage decision."),
             ("check", "Check", "Read it aloud with a stopwatch; run the shot check.")],
      tip="Write in this order. Dialogue written before the beat sheet is always too long.",
      x="A scene breakdown moves in a fixed order: the arc row from your bible, then a timed beat sheet, then the script, then the shot list. Do not start with dialogue. "
        "Lines written before the beats are timed are always too long, and cutting them later costs more than writing them short."),
]

DISCUSS = dict(k="prompt", t="Read-Aloud Test: Which Line Can Go?", s="In pairs: cut this 85-word scene to 45 words or fewer. Three minutes. Read your version aloud.",
      text="DARREN: Good evening, Mei Lin. I am sorry to come so late at night.\n"
           "MEI LIN: It's fine, Darren. What is this about?\n"
           "DARREN: As you know, my father owns this shophouse, and he has decided to sell it.\n"
           "MEI LIN: Sell it? But my grandmother rented this place for forty-eight years!\n"
           "DARREN: I know, and I am very sorry, but the sale will complete in thirty days from today.\n"
           "MEI LIN: Thirty days? That is not enough time. Who is the buyer?\n"
           "DARREN: I am afraid I am not allowed to tell you that.",
      side=[("eye", "Cut what we can see", "The hour, the place, who they are."), ("clock", "Enter late", "Start on the notice, not on 'Good evening'."),
            ("target", "Keep what is new", "Thirty days. Sold. He cannot say to whom.")], label="SCENE  ·  85 spoken words  ·  cut to 45",
      x="Discussion. Cut an 85-word scene to 45 words or fewer and read it aloud. Remove greetings and anything the picture shows. Keep only what is new: the shop is sold, in thirty days, to a buyer he cannot name.")

DEMO1 = [
 dict(k="storyboard", t="Episode 1 as Eight Vertical Shots", s="Your trainer turns the beat sheet into a shot list and decides, shot by shot, what the video model makes.",
      frames=_frames(_SH),
      tip="Four shots are generated, one is implied by sound, and three are built in the editor: the photograph, the notice and the phone screen.",
      x="Demonstration. The trainer converts the Episode 1 beat sheet into eight vertical shots. Each shot has a framing, one subject, one action and a coverage decision: generate, imply or editor. "
        "Anything the viewer must read, such as the sale notice, the phone screen and the end card, is built in the editor."),
]

B = [
 dict(k="table", t="The Shot List Is the Contract with Tomorrow", s="Nine columns. Fill them today and tomorrow's prompts almost write themselves.",
      head=["Column", "What goes in it", "Why it matters"],
      body=[("shot, start, end", "Number and timing; no shot longer than 10 seconds", "Generated clips are short; long takes break"),
            ("framing", "ECU, CU, MCU, MS or insert", "Tall frames favour close framings"),
            ("subject", "ONE character or ONE object", "Two faces in a frame is where consistency fails"),
            ("action", "ONE action", "Two actions blur into neither"),
            ("location", "Named the same way every time", "The same words produce the same place"),
            ("sound", "Dialogue, voice-over, effect or music", "Sound can carry a beat the picture skips"),
            ("coverage", "generate, imply or editor", "Decides what you spend generation on")],
      colw=[2.3, 4.9, 4.9],
      x="A shot list has one row per shot. Give each shot a number and timing, a framing, one subject, one action, a location named the same way every time, its sound and a coverage decision. "
        "One subject and one action per shot is the rule that most improves AI-generated video."),
 dict(k="cards", t="Coverage: Generate It, Imply It or Build It in the Editor", s="You do not need to generate everything the script mentions. Choose the cheapest way to make the viewer believe it.", cols=3,
      items=[("Generate", "The video model makes the shot. Use it for faces, hands, objects and mood: what must be seen.", "wand"),
             ("Imply", "A sound, a reaction or a cutaway tells it. A door slam over a close-up is a person leaving. Nothing new is generated.", "eyecheck"),
             ("Editor", "Typed in CapCut: notices, phone screens, signs, title cards, the end card. Text is always exact.", "edit")],
      tip="Episode 1: four shots generated, one implied, three built in the editor. Fewer generated shots means fewer consistency problems.",
      x="Coverage planning decides how each moment reaches the screen. Generate what must be seen. Imply what sound, a reaction or a cutaway can tell. Build readable text in the editor. "
        "The fewer shots you generate, the fewer chances there are for a face or a room to change between shots."),
 dict(k="compare", t="Write to What the Tools Can Shoot", s="The picture as at 20 November 2026. The list will shift; the habit of testing before you plan will not.",
      left=("Works well today", "check", ["One character, one action, 3 to 10 seconds", "Close-ups and inserts of hands and objects", "Slow camera moves and atmosphere: steam, rain, light through shutters",
                                          "A still image with a slow push-in, under voice-over"]),
      right=("Plan around it", "alert", ["Readable text: type it in the editor", "Two people interacting: cut two singles", "The same face across shots: one character sheet, attached every time",
                                         "Long lines in lip-sync: keep lines short or put them over a reaction"]),
      tip="Before you lock a shot list, generate one test shot of the hardest row. If it fails three times, rewrite the shot, not the prompt.",
      x="Write the script to what the tools can produce. Today they handle one character doing one thing for a few seconds, close framings, slow camera moves and atmosphere. "
        "They struggle with readable text, two people interacting in one frame, the same face across shots, and long lines of lip-synced speech. Plan around those and the episode becomes producible."),
]

DEMO2 = [
 dict(k="table", t="Two Shots the Tools Cannot Shoot, Rewritten", s="Your trainer fixes the shot list, then runs shot_check.py.",
      head=["As first written", "The problem", "Rewritten"],
      body=[("MS two-shot: Darren hands Mei Lin the sale notice and she reads it aloud", "Two people, two actions, readable text",
             "Shot 4: Darren holds out a blank sheet (generate). Shot 5: the notice, typed (editor). Shot 6: Mei Lin's reaction (generate)."),
            ("CU: Mei Lin's phone shows 'Voice message from Ah Ma, 0:42' and she presses play", "Readable text on a generated screen; fine finger work",
             "Shot 7: a phone screen with a waveform, built in the editor, with Ah Ma's voice over it.")],
      colw=[4.0, 3.0, 5.1],
      tip="python3 scripts/shot_check.py outputs/shot-list.csv → shots: 8   total: 60s   generate: 4   imply: 1   editor: 3   RESULT: SHOT LIST OK",
      x="Demonstration. The trainer rewrites two shots. A two-shot in which one character hands a notice to another becomes three: a single of Darren with a blank sheet, the notice typed in the editor, "
        "and a single of Mei Lin reacting. A phone screen with readable text becomes an editor-built screen under a voice-over. The shot check then passes."),
]

DEBRIEF = dict(k="cards", t="Lab 3 Debrief and Day 1 Recap: Can Your Partner Shoot It?", s="Swap shot lists. Mark any shot your partner cannot generate tomorrow.", cols=3, dark=True,
      items=[("Mark the risky shot", "Circle one shot with two people, two actions or readable text.", "alert"),
             ("Offer the rewrite", "Split it, imply it or send it to the editor. Say which.", "pen"),
             ("Day 1 in one line", "Format, story, script: which of the three will you still be fixing tonight?", "flag")],
      x="Discussion. Swap shot lists with a partner, circle the shot most likely to fail in generation and propose a rewrite. Then recap Day 1 in one line each.")
