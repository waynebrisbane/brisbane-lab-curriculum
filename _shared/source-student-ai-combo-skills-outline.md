# Student and AI lesson design (Brisbane Lab)

## 1. The idea in one paragraph
Every trainee will work with an AI agent or large language model. So instead of writing lessons for students and separate instructions for AI tools, each lab skill is written once, as a combo skill: a small folder of plain markdown files that (a) tells the AI exactly how to do the task correctly and how to teach it, and (b) teaches the student the method in their preferred learning style. The student learns at their own pace, the analysis is done the same way every time, and the skill stays useful long after the lesson, as an implementation tool for future projects.

## 2. Core principles
- No black boxes. The student must be able to explain why a method fits, what the output means and how to write it up. Running the code is the easy part; the learning is the deliverable.
- Learn your way. Each student fills out a learner profile once (visual, worked example, formal math, video, code-first). The AI adapts the lesson to it.
- One standard way. Each skill comes with a standard lab script, so every student's output looks the same and can be checked.
- Real data, real tables. Lessons follow how a project actually develops, and every method is taught for the table or figure it ends up in.
- Guardrails built in. Approved data only; patient data only inside UCLA-approved tools; no fishing for p-values; mentor sign-off before anything goes into an abstract.

## 3. What a combo skill contains
- SKILL.md (the AI): how to choose, check, run and interpret the method, and how to teach it.
- STUDENT_GUIDE.md (the student): intuition, decision table, write-up templates, resources, self-check questions.
- scripts/ (both): one standard Python implementation.
- examples/ (both): simulated practice data (no patient information), plus an instructor answer key.
- templates/ (student): starting files (e.g. a cleaning script or learner profile).

## 4. The six-step template (identical for every skill)
1. Is this the right tool? The student states the question, outcome and variable types; the AI checks the method fits, and redirects if not.
2. Look first. Plots and checks before any test.
3. Run it. Standard lab script, output laid out notebook-style.
4. Teach-back. The student explains the result; the AI corrects common misreadings.
5. Write it. One Methods sentence and one Results sentence, feeding the writing track.
6. Guardrails and close the loop. Data rules, mentor sign-off, and a note in the learner profile on what worked.

## 5. Weekly rhythm
The 2027 calendar is [docs/curriculum-schedule-2027.md](../docs/curriculum-schedule-2027.md) (draft).
- One lesson per week.
- Homework in three parts, submitted as a Jupyter notebook: (1) run the method on the lab teaching dataset (answer is known, so it can be checked); (2) run it on your own project data (approved data, approved tools); (3) write a short teach-back paragraph, as you would explain it to a co-author.
- Scientific writing runs in parallel through the Stanford Writing in the Sciences modules listed on that schedule.
