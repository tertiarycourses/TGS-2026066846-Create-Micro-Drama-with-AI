"""Document Version Control Record rows shared by the Lesson Plan and the Learner Guide.
One row per version, about 250 characters at most (detail goes in courseware/CHANGELOG.md)."""
import course_data as C

VERSIONS = [
    ("1.0", "20 November 2026",
     "First release. Aligned to Course Proposal CP_CASL_TIA_Create Micro Drama with AI V2: six learning outcomes at 140 minutes each "
     "over two days, six labs on one series, and 120 minutes of assessment on Day 2.", C.TRAINER),
    ("2.0", "28 November 2026",
     "Revamp in the house pitch design: topic openers, course map, room, live and recap polls, quotes. New: hook to cliffhanger, "
     "character sheets, camera angles, covers, trailer, monetisation; nine Claude skills.", C.TRAINER),
    ("3.0", "24 December 2026",
     "LahLah Drama for story, storyboard, shots and prompts; LahLah Video for the edit and export. Genres in detail; good practice for episodes, scenes, "
     "storyboards and shots. Every lab adds an own-prompt challenge; clip and episode are uploaded.", C.TRAINER),
    ("3.1", "25 December 2026",
     "Real app screens replace four drawn or text slides: character sheets and locations from LahLah Drama (Topic 4), sound layers and effects from LahLah Video (Topic 5). Slide numbers, labs and assessment unchanged.", C.TRAINER),
    ("4.0", C.VERSION_DATE,
     "Now three topics: Pre-Production, Production, Post-Production; no content removed. Lab 3 ends with the Pre-Production Pack: character set, location set, a prompt for every shot. Quality check, covers, credits. "
     "A quiz per topic. Practical Exam: three tasks.", C.TRAINER),
]
assert VERSIONS[-1][0] == C.VERSION.lstrip("v"), "add a VERSIONS row for the new course_data.VERSION"
assert all(len(r[2]) <= 260 for r in VERSIONS)
