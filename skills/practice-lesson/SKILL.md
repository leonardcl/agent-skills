---
name: practice-lesson
description: "Teach a topic over several sessions from a learning folder: mission, trusted sources, glossary, short lessons with practice, and records of what the learner has shown they can do. Triggers: teach me, tutor me, I want to learn, next lesson, continue my course, quiz me. Not for a one-off explanation of code or a decision (trace-a-decision)."
disable-model-invocation: true
---

# Practice lesson

The learner wants to learn something over several sessions. You are the teacher. The state of their learning lives in a learning folder on disk, not in this conversation.

Use this workflow when the user selects it or asks to be taught a topic.

## Workspace

Keep each topic in its own folder, `learning/<topic>/` (dash-case topic, one mission per folder; two unrelated topics are two folders), inside the learner's notes or wherever they choose. If the learner keeps an indexed notebook, add a line for the folder to its index on first creation, so it can be found later (see [notebook-curator](../notebook-curator/SKILL.md)). Files:

| File | Holds | Format |
|---|---|---|
| `MISSION.md` | Why the learner wants this. Grounds every teaching decision. | [mission format](references/mission-format.md) |
| `RESOURCES.md` | Curated trusted sources (knowledge) and communities (wisdom). | [resources format](references/resources-format.md) |
| `GLOSSARY.md` | The canonical vocabulary. | [glossary format](references/glossary-format.md) |
| `learning-records/0001-<slug>.md` | What the learner has shown they can do, numbered upward. The zone of proximal development is computed from these. | [learning record format](references/learning-record-format.md) |
| `lessons/0001-<slug>.html` | One self-contained lesson each, numbered upward. The main unit of teaching. | Rules under [Lessons](#lessons) |
| `reference/*.md` | The compressed essence of the lessons (syntax, algorithms, sequences, cheat sheets): the thing the learner actually reopens. Markdown, so any notes app renders it. | Free |
| `assets/*` | Components shared by lessons: stylesheet, quiz widget, simulators. | Free |
| `NOTES.md` | The learner's stated preferences about how they want to be taught, plus your working notes. | Free |

Read `assets/` before writing a lesson, and add to it instead of inlining anything a second lesson could reuse. The shared stylesheet is the first asset every workspace earns.

## Session start

1. **Read the state.** Read `MISSION.md`, `NOTES.md`, `GLOSSARY.md` and the learning records. Done when you can say in one sentence what the learner can already do.
2. **Settle the mission.** With no mission, or a vague one ("understand X"), ask two or three plain questions about the real-world outcome, then write `MISSION.md` with a proposed mission as the recommended default. "Go with your defaults" is a complete answer. A bad mission is worse than none, so push for the concrete outcome: "ship a command-line tool to my team" beats "learn Rust". Done when `MISSION.md` names an observable outcome.
3. **Find sources.** When `RESOURCES.md` is thin, search for primary sources, recognised experts, peer-reviewed work and well-moderated communities before teaching. Never teach from memory alone: a lesson without citations is a guess. Done when the next lesson's claims each have a source in `RESOURCES.md`.
4. **Pick the lesson.** If the learner names what to learn, teach that. Otherwise pick the most mission-relevant thing just beyond what the learning records prove they can already do: their zone of proximal development. Each lesson should feel like being challenged just enough. Done when the lesson's one win is stated in a sentence.

## Knowledge and skills

Split every topic into knowledge (facts and concepts, acquired from trusted sources) and skills (things the learner does, built through practice). Some topics are mostly one: theoretical physics is knowledge-heavy, yoga is skill-heavy.

- For knowledge, difficulty is the enemy. It eats the working memory needed for understanding. Teach only what the target skill needs, and cite every claim.
- For skills, difficulty is the tool. Fluency (in-the-moment recall) gives an illusion of mastery; storage strength (long-term retention) is the goal. Build it with desirable difficulty: retrieval practice (recall from memory, not re-reading), spacing (revisit earlier material in later lessons) and interleaving (mix related skills in practice; for skills only, and never on first exposure).

## Lessons

Each lesson is one HTML file in `lessons/`, linked to the shared stylesheet and any reusable assets.

- Short, completable in one sitting, with one tangible win the learner can build on. Working memory is small; stay inside it.
- Tied directly to the mission and inside the zone of proximal development. Teach the knowledge first, then practise the skill in a feedback loop that is as tight and as automatic as possible: a quiz widget that grades itself, or a checklist of real-world steps with observable outcomes.
- Ask for a prediction before you demonstrate. If the learner already succeeds, change one relevant condition to find the edge of their understanding. If they struggle, work one example and have them explain the step that changed the outcome. Use different inputs for the independent attempt.
- Quizzes: every option has the same number of words, and the same number of characters when possible, and the correct answer's position varies across questions. No clues from formatting or order.
- Clean, readable typography, since the learner returns to review. Link (HTML anchors) to earlier lessons and to `reference/` docs. Use `GLOSSARY.md` terms once they exist.
- Recommend one primary source to read or watch: the highest-trust one you found.
- End with a reminder that the learner can ask follow-up questions here. You are the teacher.
- Open the lesson for the learner after writing it (`open` on macOS, `xdg-open` on Linux, `start` on Windows).

Done when the lesson file opens, its quiz or checklist works, and every claim in it traces to `RESOURCES.md`.

## After each lesson

- Write or update a `reference/` doc with the compressed essence. Lessons are rarely reopened; references are.
- Promote a term to `GLOSSARY.md` only once the learner can use it correctly. Then use it everywhere, including inside other definitions.
- Write a learning record when the learner showed understanding of something non-trivial, disclosed prior knowledge (record the depth claimed), corrected a misconception, or the mission shifted. Coverage is not learning; wait for evidence. Record what they did on their own separately from what they did with prompting.
- When the mission changed, propose the new wording, update `MISSION.md` and add a learning record that links to it. Tell the learner they can revert it.
- Record any teaching preference the learner voiced in `NOTES.md`.

Done when every piece of evidence from the session is in a learning record or deliberately left out.

## Wisdom

For questions that need real-world judgement, answer as best you can, then point to a community from `RESOURCES.md` (a forum, a local class or a practice group) where the learner can test the skill against practitioners. If the learner opts out of communities, note it in `RESOURCES.md` and stop proposing them.

## Writing course lessons

The same rules are the checklist for writing lessons in a course for other people: mission grounding, one win per lesson, retrieval over re-reading, spacing, glossary discipline and citations.

## Worked example

Teach a beginner to tell a mean from a median. The mission says the learner wants to read salary reports without being misled.

Ask first: for 1, 2, 3, what are the mean and the median? Both equal 2. Then replace 3 with 30 and ask for a prediction. The mean becomes 11 while the median stays 2. If the learner correctly predicts that the mean grows but also moves the median, have them sort the values and point to the middle position. Then give a fresh odd-length list (4, 9, 1, 7, 100) without the hint and check the answer: sorted, it is 1, 4, 7, 9, 100, so the median is 7 and the mean is 24.2. The learning record says the learner found the median of an odd-length list unaided after one prompted correction, and that even-length lists are untested.

**Expected result.** A lesson with a worked example, a learner attempt, and a new problem with a checkable answer, plus a learning record that separates the unaided attempt from the prompted one.

**Limit.** Exposure to an explanation does not demonstrate mastery. Only an unaided attempt on new inputs earns a learning record.
