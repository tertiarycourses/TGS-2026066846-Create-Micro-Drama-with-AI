"""Topic 6 · Publishing and Performance Analysis (LO6). Same spec format as content_t1.py."""
import mock_data as M

_C = M.CURVES; _S = M.SUMMARY
def _pct(e, s): return f"{_C[e][s]:.0f}%"
def _eng(e): return f"{(_S[e]['likes'] + _S[e]['comments'] + _S[e]['shares']) / _S[e]['views'] * 100:.1f}%"
_MOCK = "Course mock data for The Kueh Heiress, Episodes 1 to 3 (labs/lab-06-publish-and-analyse/data). Illustrative, not a benchmark."

A = [
 dict(k="table", t="Export Once, Deliver to Three Platforms", s="One master file serves all three feeds if you export to these settings.",
      head=["Setting", "Use", "Why"],
      body=[("Shape and size", "9:16, 1080 x 1920", "Fills a phone screen; YouTube Shorts accepts square or vertical video"),
            ("Length", "3 minutes or less; this series runs 60 to 75 seconds", "YouTube Shorts accepts up to 3 minutes"),
            ("Format", "MP4 (H.264), 30 frames per second, stereo audio", "Accepted for upload by all three platforms"),
            ("Captions", "Burned into the picture", "They survive every platform and every re-post"),
            ("AI disclosure", "Label on at upload", "Required by TikTok and YouTube for realistic AI-generated content"),
            ("File name", "kueh-heiress-ep1.mp4", "Series, episode, no spaces: you will have six of these")],
      colw=[2.2, 4.6, 5.3],
      src="YouTube Help: Upload YouTube Shorts; Disclosing use of GenAI content · TikTok Support: AI-generated content (checked 20 Nov 2026). Check each platform's current upload page before you publish.",
      x="Export one master file for all three platforms: a 9:16 frame at 1080 by 1920, three minutes or less, MP4 at 30 frames per second, with captions burned into the picture. "
        "Switch on the AI disclosure at upload, and name files by series and episode. Platform requirements change, so check the upload page before you publish."),
 dict(k="cards", t="The Publishing Pack: Five Things Around the Video", s="Viewers judge these before they see a frame of your episode.", cols=5,
      items=[("Title", "States the hook, with the episode number. 40 characters or fewer. No spoiler.", "pen"),
             ("Cover frame", "One clear face or object, chosen from the episode. The same layout all series.", "image"),
             ("Caption", "The first line ends on a question. It must match what the episode delivers.", "chat"),
             ("Hook check", "The first 3 seconds play without sound or context. Do they still ask a question?", "bolt"),
             ("Pinned comment", "Points to the next episode and says when it arrives.", "send")],
      tip="A title that promises what the episode does not deliver wins the tap and loses the next six episodes.",
      x="A publishing pack surrounds the video: a title that states the hook and the episode number, a cover frame chosen from the episode, a caption whose first line ends on a question, "
        "a check that the first three seconds work without sound, and a pinned comment that points to the next episode. Never promise in the title what the episode does not deliver."),
 dict(k="table", t="Three Numbers Tell You What Happened", s="Platforms name them differently. The definitions below are the ones this course uses.",
      head=["Metric", "Definition", "What it judges", "Episode 1"],
      body=[("Viewed vs swiped away", "Share of viewers still watching at second 3", "The hook, the cover frame and the title", _pct(1, 3)),
            ("Completion rate", "Share still watching at the last second", "The whole structure, and whether the cliffhanger was reached", _pct(1, 60)),
            ("Engagement rate", "(Likes + comments + shares) divided by views", "Whether the episode gave people something to react to", _eng(1)),
            ("Retention curve", "Share still watching at every second", "Each beat, timed to the second", "see next slide")],
      colw=[2.4, 4.2, 3.9, 1.6],
      src=_MOCK + " YouTube Studio labels the first metric 'Viewed vs swiped away' for Shorts.",
      x="Three numbers summarise an episode. Viewed versus swiped away is the share of viewers still watching at second three; it judges the hook, the cover and the title. "
        "Completion rate is the share still watching at the end; it judges the structure. Engagement rate is likes, comments and shares divided by views. "
        "The retention curve shows the share still watching at every second and lets you judge each beat."),
 dict(k="chart", t="Three Episodes, Three Curves, Three Different Problems",
      s="Retention for Episodes 1 to 3. Each line loses viewers in a different place.",
      cats=[str(i) for i in range(0, 59)], series={"Episode 1": _C[1][:59], "Episode 2": _C[2][:59], "Episode 3": _C[3][:59]},
      takeaways=[("Episode 1: a step at 13 to 19 s", "A good hook (71% stay), then 11 points lost in six seconds of the setup."),
                 ("Episode 2: a slide at 28 to 34 s", "The middle sags: 11 points lost in six seconds, before the turn arrives."),
                 ("Episode 3: lost at the start", "Only 52% remain at second 4, and a second step falls at 43 to 49 s.")],
      src=_MOCK + " Chart shows seconds 0 to 58.", ytitle="% still watching",
      x="Three episodes show three patterns. Episode 1 hooks well, then loses eleven points in six seconds during the setup. Episode 2 slides in the middle, losing eleven points in six seconds before its turn arrives. "
        "Episode 3 loses almost half its viewers in the first four seconds and drops again late. Each pattern points to a different kind of problem."),
]

DISCUSS = dict(k="compare", t="What Does Each Curve Say About Structure?", s="In pairs, read the two descriptions. Is the problem the hook, the middle or the ending?",
      left=("Curve X", "chart", ["85% still watching at second 3", "A steady fall to 30% by second 30", "Flat from there to the end", "High share rate among those who finish"]),
      right=("Curve Y", "chart", ["48% still watching at second 3", "Almost flat from second 3 to the end", "42% complete the episode", "Low views, high follow rate"]),
      tip="Curve X: a strong hook and a weak middle. Curve Y: a strong episode almost nobody chose to start. Which is cheaper to fix?",
      x="Discussion. Curve X keeps 85% at second three and then falls steadily to 30% by the half-way mark: a strong hook and a weak middle. "
        "Curve Y loses half its viewers by second three but then stays nearly flat: a strong episode with a weak opening or cover. Decide which is cheaper to fix.")

DEMO1 = [
 dict(k="table", t="Reading the Analytics Pack: Numbers First, Causes Second", s="Your trainer runs retention_report.py, then marks each drop on the beat sheet.",
      head=["Episode", "Viewed vs swiped (3 s)", "Completion", "Engagement", "Steepest drop after the opening"],
      body=[("1 · The Tin", _pct(1, 3), _pct(1, 60), _eng(1), "13 to 19 s: minus 11 points"),
            ("2 · The Offer", _pct(2, 3), _pct(2, 62), _eng(2), "28 to 34 s: minus 11 points"),
            ("3 · Half a Card", _pct(3, 3), _pct(3, 58), _eng(3), "43 to 49 s: minus 9 points (and only 52% remain at second 4)")],
      colw=[2.2, 2.4, 1.7, 1.8, 4.0],
      tip="python3 scripts/retention_report.py data/analytics-ep1-3.csv. Or paste both tables into your AI assistant and ask for numbers only.",
      src=_MOCK,
      x="Demonstration. The trainer runs the retention report on the analytics pack and reads the numbers before discussing causes: the share still watching at second three, the completion rate, "
        "the engagement rate and, after the opening three seconds, the steepest drop for each episode. The fall in the first three seconds is read separately, as viewed versus swiped away."),
]

B = [
 dict(k="table", t="Where They Left, and What Was on Screen", s="A drop is only a number until you put it beside the beat sheet. The opening fall is the swipe decision; the drops below come after it, except where the opening itself is the problem.",
      head=["The drop", "On screen in those seconds", "Cause", "Kind"],
      body=[("EP 1 · 13 to 19 s", "A slow push-in on the 1978 photograph; the voice-over explains who Ah Ma was", "The line says what the picture already shows", "SCRIPT"),
            ("EP 2 · 28 to 34 s", "Polite talk about rent across the counter; the turn comes at second 40", "Thirty-seven seconds of setup with no new information", "STRUCTURE"),
            ("EP 3 · 0 to 4 s", "A 'Previously on' title card over a montage, music only", "A recap delays the hook", "STRUCTURE"),
            ("EP 3 · 43 to 49 s", "Darren tastes the kueh; loud music over the dialogue; captions missing", "The viewer cannot follow the line", "EDIT")],
      colw=[2.0, 5.0, 3.6, 1.5],
      src=_MOCK,
      x="To read a drop, find the beat that was on screen in those seconds. In Episode 1 viewers left while a voice-over explained a photograph they could already see: a scripting problem. "
        "In Episode 2 they left during a long stretch of setup before a late turn: a structural problem. Episode 3 opened on a recap card, another structural problem, and later lost viewers "
        "when music covered the dialogue and captions were missing: an editing problem."),
 dict(k="cards", t="Every Cause Is One of Three Kinds", s="Name the kind and you know who fixes it, and where.", cols=3,
      items=[("Structure", "A beat is late, missing or in the wrong place. Signs: an early cliff, or a long slide in the middle. Fix it in the beat sheet.", "route"),
             ("Script", "A line or scene does not earn its time. Signs: a step during dialogue or voice-over. Fix it by cutting lines.", "pen"),
             ("Edit", "Pace, sound, captions or a visible join. Signs: a step at a cut, or where sound and captions fail. Fix it on the timeline.", "film")],
      tip="'It was boring' is not a cause. Say what was on screen, and which of the three it was.",
      x="Every cause of a drop is one of three kinds. A structural cause is a beat that is late, missing or misplaced, and it is fixed in the beat sheet. A scripting cause is a line or scene "
        "that does not earn its time, fixed by cutting. An editing cause is pace, sound, captions or a visible join, fixed on the timeline. 'It was boring' is not a cause."),
 dict(k="table", t="From Finding to Change: Decide What Episode 4 Does Differently", s="A change is ready when an editor could carry it out without asking you a question.",
      head=["Kind", "Evidence", "Change for Episode 4", "How we will know"],
      body=[("STRUCTURE", "EP 2, 28 to 34 s: minus 11 points", "Land the turn by second 25: reveal the buyer's name at second 22", "Completion 38% or higher"),
            ("SCRIPT", "EP 1, 13 to 19 s: minus 11 points", "Cut every line that describes the picture; one line of 6 words over any still", "No 6-second window loses more than 6 points"),
            ("EDIT", "EP 3, 0 to 4 s and 43 to 49 s", "No recap card; music 15 dB under dialogue; every line captioned", "65% or more still watching at second 3")],
      colw=[1.6, 3.2, 4.6, 2.7],
      tip="One change of each kind, each tied to a number and a target. Then publish Episode 4 and read the curve again.",
      x="Turn each finding into a change that is specific enough for an editor to carry out, and give it a target. For structure: land the turn of Episode 4 by second 25. "
        "For script: cut every line that describes the picture. For the edit: remove the recap card, keep music fifteen decibels under dialogue and caption every line. "
        "Each change names the metric that will show whether it worked."),
]

DEMO2 = [
 dict(k="loop", t="The Analysis Loop You Run After Every Episode", s="Your trainer completes one Change Plan row live, from the number to the target.",
      steps=[("chart", "Read", "Second 3, the last second, and the steepest drop after the opening."), ("search", "Match", "The beat on screen in those seconds."),
             ("lightbulb", "Name", "Structure, script or edit."), ("flag", "Decide", "One change an editor could carry out."), ("target", "Target", "The metric and the figure that will prove it.")],
      tip="python3 scripts/change_plan_check.py outputs/change-plan.csv → RESULT: CHANGE PLAN OK",
      x="Demonstration. The trainer completes one row of the Change Plan: read the number, match it to the beat on screen, name the kind of cause, decide one specific change and set a target metric. "
        "This loop is repeated after every episode."),
]

DEBRIEF = dict(k="cards", t="Lab 6 Debrief and Course Recap: One Change Each", s="Go round the room. Each learner states one change, its evidence and its target.", cols=3, dark=True,
      items=[("Your finding", "The episode, the seconds and the number.", "chart"),
             ("Your change", "What Episode 4 does differently, in one sentence.", "flag"),
             ("Your target", "The metric and the figure you will check.", "target")],
      x="Discussion. Each learner states one finding with its evidence, the change it leads to and the target that will show whether it worked. This closes the course content before the assessment.")
