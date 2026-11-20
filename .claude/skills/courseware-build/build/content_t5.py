"""Topic 5 · Immersive Editing for Vertical Episodes (LO5). Same spec format as content_t1.py."""
from ccdeck import SOFT, WHITE, INK
CLEAR = "E9C9BD"; FACE = "DCEBEA"; CAP = "21201C"

A = [
 dict(k="statement", big="Immersive means the viewer forgets\nthere were six separate clips.", t="Immersive means the viewer forgets there were six separate clips.",
      small="Immersive video editing is the craft of making footage, sound and effects feel like one continuous world on a screen held in one hand. "
            "On a phone, that comes from four things: pace, continuity, sound and a consistent look.",
      x="Immersive video editing makes separate pieces of footage, sound and effects feel like one continuous world. On a vertical phone screen, immersion depends on four things: "
        "a pace that never gives the thumb a reason to move, continuity across shots, sound that fills the space and a consistent look."),
 dict(k="flow", t="Assembly: Build the Episode in Five Passes", s="Do not polish shot 1 before shot 8 is on the timeline. Each pass has one job.",
      steps=[("layers", "Rough cut", "Every shot on a 9:16 timeline, in order, untrimmed."), ("clock", "Tighten", "Trim each shot to its beat. The hook ends by second 3."),
             ("eyecheck", "Continuity", "Fix what jumps at the joins: light, colour, eyeline."), ("megaphone", "Sound", "Dialogue, room tone, effects, then music."),
             ("pen", "Finish", "Colour, captions, titles, end card, export.")],
      tip="Play the whole episode after every pass, on a phone if you can. Problems hide at laptop size.",
      x="Assemble an episode in five passes. First a rough cut with every shot in order. Then tighten each shot to its beat. Then fix continuity at the joins. Then build the sound. "
        "Then finish with colour, captions, titles and the export. Play the whole episode after each pass."),
 dict(k="beats", t="Pace: Shot Lengths Are a Rhythm, Not an Average", s="Episode 1 of The Kueh Heiress. Short, long, short: the pattern keeps the eye working.",
      segs=[("1", 0, 3), ("2", 3, 11), ("3", 11, 20), ("4", 20, 27), ("5", 27, 34), ("6", 34, 44), ("7", 44, 53), ("8", 53, 60)], total=60,
      cards_=[("Open fast", "A 3-second hook, then an 8-second shot to let the viewer land."),
              ("Vary the length", "No two neighbours the same. A run of equal shots feels like a slideshow."),
              ("Slow for meaning", "The longest shots carry the photograph and the voice note."),
              ("Close fast", "The final shot is short and cuts on a half-finished word.")],
      tip="Working limits for a 60-second episode: no shot over 10 seconds, average under 8.",
      x="Pace is the rhythm of shot lengths. Open with a short hook and follow it with a longer shot. Vary neighbouring shots so the episode never feels like a slideshow. "
        "Give the longest shots to moments that carry meaning, and close with a short shot. As working limits, keep every shot under ten seconds and the average under eight."),
 dict(k="cards", t="Three Cuts That Keep a Thumb Still", s="Where you cut matters more than how often.", cols=3,
      items=[("Cut on action", "Leave a movement half-finished in one shot and complete it in the next. Darren's hand reaches out; the notice arrives.", "hand"),
             ("Cut on a question", "End a shot the instant the viewer wants to see something else. The gap in the cards; cut.", "question"),
             ("Lead with sound", "Start the next shot's sound a few frames before the picture. The phone buzzes before we see it.", "megaphone")],
      tip="Remove any shot whose only job is to repeat what the last one showed. That is the commonest reason an episode runs long.",
      x="Three kinds of cut hold attention. Cut on action, so a movement begun in one shot finishes in the next. Cut on a question, the moment the viewer wants to see something else. "
        "Lead with sound, starting the next shot's audio just before its picture. And remove any shot that only repeats the previous one."),
]

DISCUSS = dict(k="compare", t="Same Shots, Two Cuts. Which One Holds You?", s="Your trainer plays both. Vote before anyone explains.",
      left=("Cut A · 78 seconds", "pause", ["Every clip plays to its natural end", "The photograph holds for 14 seconds", "Music starts at second 0 and never changes", "Captions appear a beat after the line"]),
      right=("Cut B · 60 seconds", "bolt", ["Each shot ends on its beat", "The photograph holds for 9 seconds, under one line", "Silence until the notice; music enters at the turn", "Captions land with the first word"]),
      tip="Name the second in Cut A where you first wanted to look away. What was on screen?",
      x="Discussion. Compare two cuts of the same shots. Cut A lets every clip play out and runs 78 seconds. Cut B trims each shot to its beat and runs 60. Vote for the one that holds you, then name the second where the other lost you.")

DEMO1 = [
 dict(k="table", t="The Trainer's Edit Decision List for Episode 1", s="Every cut has a reason you can say aloud. If you cannot, the cut is in the wrong place.",
      head=["Shot", "In–out", "Why the cut is there", "Continuity fix"],
      body=[("1", "0–3 s", "The moment the gap is seen: the question is asked", ""),
            ("2", "3–11 s", "Her finger stops at the gap", ""),
            ("4", "20–27 s", "His hand reaches out; the paper finishes the move in shot 5", "Flipped so Darren looks screen-left, towards Mei Lin"),
            ("6", "34–44 s", "The phone buzz starts 10 frames before the cut", "Same warm colour adjustment pasted on shots 2 and 6"),
            ("8", "53–60 s", "Cut to black on the half-finished word", "")],
      colw=[0.9, 1.4, 5.6, 4.2],
      tip="CapCut: New project → Ratio 9:16. Trim with the clip edges; split with the split tool; copy and paste an adjustment from one clip to another.",
      x="Demonstration. The trainer assembles Episode 1 on a 9:16 timeline in CapCut, trims each shot to the beat sheet and records every cut in an edit decision list with its reason. "
        "Two continuity fixes are logged: a shot is flipped so the eyelines meet, and one colour adjustment is pasted on two shots so they match."),
]

B = [
 dict(k="table", t="Continuity: Hiding the Joins Between Separately Generated Shots", s="Each clip was made alone. The edit is where they agree to be one scene.",
      head=["What jumps", "Why it happens", "The fix in the edit"],
      body=[("Colour and light", "Each generation picks its own white balance", "Paste one colour adjustment on every shot in the scene; lower saturation together"),
            ("Eyeline", "Characters face the same way in both singles", "Flip one shot so they look towards each other"),
            ("Props and costume", "A watch or a sleeve changes between shots", "Crop it out, or cut away to an insert between them"),
            ("Position in the room", "The background shifts", "Use tighter framings; blur or darken the background"),
            ("A cut that still jars", "The eye catches the difference", "Insert a cutaway, or let a sound start before the cut")],
      colw=[2.4, 4.0, 5.7],
      x="Shots generated separately do not match on their own. Fix colour and light by pasting the same adjustment on every shot in a scene. Fix eyelines by flipping a shot. "
        "Hide a changed prop by cropping or by cutting away to an insert. Tighten framings so the background matters less. Where a cut still jars, cover it with a cutaway or a sound that starts before the cut."),
 dict(k="rows", t="Sound Design: Four Layers, Mixed in This Order", dark=True, s="Build the sound from the most important layer down. Music comes last and stays under the voices.",
      items=[("chat", "1 · Dialogue and voice-over", "Place and level the voices first. Peaks near -6 dB. Every word must be clear on a phone speaker."),
             ("server", "2 · Room tone", "A quiet bed under the whole episode, so silence never drops to digital nothing."),
             ("bolt", "3 · Sound effects", "Two or three on actions: the lid, the shutter, the phone. Start each a few frames early."),
             ("megaphone", "4 · Music", "Last, and 12 to 18 dB under the dialogue. Bring it in at the turn; take it out for the last line.")],
      tip="Check the mix with your eyes closed, then on a phone speaker at arm's length.",
      x="Mix sound in four layers, in order of importance. Dialogue and voice-over first, peaking near minus six decibels. Then a room tone under the whole episode. Then two or three sound effects on actions. "
        "Music last, twelve to eighteen decibels under the dialogue. Check the mix with eyes closed and then on a phone speaker."),
 dict(k="phone", t="Colour, Captions and Titles: One Look from First Frame to End Card",
      s="A consistent look tells the viewer every shot belongs to the same story.",
      phones=[dict(cap="Episode frame", bands=[(0, 0.10, "", CLEAR, INK), (0.10, 1, "", "EFEBE2", INK), (0.62, 0.76, "Thirty days, Mei Lin.", CAP, WHITE), (0.80, 1.0, "", CLEAR, INK)], dots=[(0.5, 0.33, 0.6, SOFT)]),
              dict(cap="End card", bands=[(0, 1, "", CAP, WHITE), (0.36, 0.48, "THE KUEH HEIRESS", CAP, WHITE), (0.50, 0.60, "EP 2 · TOMORROW 8PM", "D97757", WHITE)])],
      points=[("image", "One grade for the series", "Warm highlights, teal shadows, slightly lowered saturation. Save it and paste it on every episode."),
              ("chat", "Captions you corrected yourself", "Auto captions first, then fix every name and Singlish word. Two lines, large, inside the safe zone."),
              ("edit", "Typed text is exact", "The sale notice, the phone screen and the end card are typed in the editor, in one typeface."),
              ("wand", "Effects serve the story", "A slow push on a still, a cut to black. No transitions that announce themselves.")],
      x="Give the series one look. Apply the same colour grade to every shot and every episode. Run auto captions, then correct names and local words by hand, and keep captions to two large lines inside the safe zone. "
        "Type readable text in the editor in one typeface. Use effects only where they serve the story: a slow push on a still, a cut to black."),
]

DEMO2 = [
 dict(k="flow", t="Caption, Balance, Export: the Last Ten Minutes", s="Your trainer finishes Episode 1 and exports it. Follow the same five steps in Lab 5.",
      steps=[("chat", "Auto captions", "Text → Auto captions. Then correct 'Mei Lin', 'ondeh' and 'Ah Ma' by hand."),
             ("list", "Place them", "Two lines, large, between the faces and the bottom 20%."),
             ("megaphone", "Balance", "Dialogue near -6 dB; music 15 dB below; room tone throughout."),
             ("edit", "End card", "'EP 2 · TOMORROW 8PM', typed, on black."),
             ("download", "Export", "1080 x 1920, 30 fps, MP4 (H.264). Play it on a phone.")],
      tip="python3 scripts/edit_check.py outputs/edit-decision-list.csv → shots: 8   total: 60s   average shot: 7.5s   RESULT: EDIT OK",
      x="Demonstration. The trainer runs auto captions and corrects the names, places the captions inside the safe zone, balances dialogue against music, types the end card and exports at 1080 by 1920, "
        "30 frames per second, MP4. The edit check then confirms the length, pace, continuity fix, caption, sound and export settings."),
]

DEBRIEF = dict(k="cards", t="Lab 5 Debrief: Screening and Peer Critique", s="Two rough cuts on the big screen. Critique the cut, not the person.", cols=3, dark=True,
      items=[("Where did you look away?", "Call out the second. The editor writes it down without defending it.", "eye"),
             ("Which join showed?", "Name one cut where two shots did not belong together.", "eyecheck"),
             ("What would you cut?", "One shot or one line the episode does not need.", "pen")],
      x="Discussion. Screen two rough cuts. The class names the second where attention dropped, one join that showed and one shot or line to remove. The editor notes the feedback without defending the cut.")
