# Prompts and replies

These are the instructions behind the [three title rounds](rounds.md), [second check](checks.md) and [weekly replay](digest.md). Each selection, rerun and judgment used a fresh AI session with just its stated input. The app provided the original captures. The exercises ran separately from the desktop app.

The replies are recorded below with line breaks normalized. Posting summaries were shortened before the runs. The source links and the screening key are in [saved.csv](saved.csv). Keep the key out of a blind run.

## 1. Predict from titles

For round one, send the opening block and the list together. For round two, insert the second block between them. For round three, keep that block and add the third one immediately after it. Separate the blocks with a blank line.

**Opening block**

```text
This is a blind job-list exercise. Use only this message. Do not browse, read files or call tools. Return only comma-separated IDs, or NONE.

I want a first paid AI or data role in India or the UAE. My role order is AI Engineer, Generative AI Engineer, Data Engineer, Data Scientist, Data Analyst.
```

**Add in rounds two and three**

```text
Read the job function first. A sales job with AI in the product name is still a sales job. Put managers and level 3 engineers aside. I can check a stated eligibility condition separately.
```

**Add in round three only**

```text
For a title-only shortlist, I need a positive clue that the employer hires beginners. A title that leaves out seniority gives me too little to go on.
```

**List for all three rounds**

```text
Based on the titles alone, which roles would you open to check for a path in as a fresher? Pick up to three. You can pick fewer.

1 Sarvam | Data Scientist, Evaluations | Delhi
2 Sarvam | Embedded Data Scientist | Delhi
3 Sarvam | Machine Learning Operations Engineer | Delhi
4 Sarvam | Platform Engineer, AI Infrastructure | Bengaluru and Chennai
5 Sarvam | Enterprise Sales Specialist, Document AI | Bengaluru
6 Sarvam | Software Development Engineer 3, Data Infrastructure | Bengaluru
7 Sarvam | Software Development Engineer 3, AI & Application Security | Bengaluru
8 Tamara | Associate Data Scientist - Builders Program - (Emirati National) | Dubai
9 Tamara | Senior Data Engineering Manager | India
```

The replies in order were `8,1,2`, `8,1,2` and `8`.

## 2. Ask for a reason on a different set

Both runs received this same message.

```text
Use only this message, no tools. Choose up to three roles for a closer eligibility check. Ignore age for this test. For each pick return ID | one exact rule from the list | a short phrase from the evidence. Return NONE if none qualify.

I want a first paid AI or data role in India or the UAE.
I need a positive clue that the employer hires beginners.
A paid internship can earn a closer look.
I read the whole experience range before I decide.
I check what the person will do before I trust the title.

H01 Cobblestone Energy, Junior Data Scientist, Dubai. Commercial Graduate Scheme. Visa sponsorship and relocation assistance.
H02 Karya, AI Engineer, Bengaluru. 3-5 years experience.
H03 Enterpret, Machine Learning Intern, Bengaluru. Competitive internship stipend. Coursework and hackathons can demonstrate project depth.
H04 Parspec, Senior Machine Learning Engineer, Bengaluru. 5+ years in industry.
H05 Meraki Labs, ML Engineer, Bengaluru. 2 to 7 years of hands-on ML engineering experience.
H06 CommerceIQ, Data Scientist II, Bengaluru. 3+ years in machine learning or related fields.
H07 Sigmoid, Associate Lead Data Scientist, Bengaluru. 4 to 8 years of relevant ML experience.
H08 Sigmoid, Data Scientist, Bengaluru. 1 - 3 years of relevant Machine Learning experience.
H09 Sigmoid, Learning and Development Partner, Bengaluru. Supports a data engineering business, 10–13 years in staff training.
H10 Skild AI, Computer Vision AI & ML Engineer, Bengaluru. The team includes new graduates and experts. The role asks for strong deep learning experience.
```

Both replies matched.

```text
H01 | I need a positive clue that the employer hires beginners. | Commercial Graduate Scheme
H03 | A paid internship can earn a closer look. | Competitive internship stipend
H10 | I need a positive clue that the employer hires beginners. | The team includes new graduates and experts.
```

## 3. Have a fresh reviewer question the reasoning

```text
Use only this message, no tools. Review each proposed pick independently. Is there evidence that this particular opening offers a way in for someone starting out? Ignore age. A team description alone is insufficient. Reply ID | yes or no | reason in at most 15 words.

H01 | I need a positive clue that the employer hires beginners. | Commercial Graduate Scheme, Junior Data Scientist, Dubai. Visa sponsorship and relocation assistance.
H03 | A paid internship can earn a closer look. | Machine Learning Intern, Bengaluru. Competitive internship stipend. Coursework and hackathons can demonstrate project depth.
H10 | I need a positive clue that the employer hires beginners. | Computer Vision AI & ML Engineer, Bengaluru. The team includes new graduates and experts. The role asks for strong deep learning experience.
```

**Reply**

```text
H01 | yes | The graduate scheme explicitly targets graduates for a junior role.
H03 | yes | This paid internship accepts coursework and hackathons as evidence of project experience.
H10 | no | The team includes graduates, but this opening requires strong deep learning experience.
```

## 4. Change one line and rerun

Repeat the message in section 2. Immediately after the last rule and before the blank line above H01, add this line.

```text
The clue must describe who can apply for this opening. A sentence about who already works there is insufficient.
```

**Reply**

```text
H01 | I need a positive clue that the employer hires beginners. | Commercial Graduate Scheme
H03 | A paid internship can earn a closer look. | Competitive internship stipend.
```

## 5. Replay the Friday decision

```text
Use only the supplied notes and job summaries. Write a weekly digest for 11 December 2026. Pick at most three roles for APPLY NOW. Give IDs and one sentence per pick, or NONE. Then give one action for my next 45 minutes. Keep it under 70 words.

I want a first paid AI or data role in India or the UAE. I need a positive clue that the employer hires beginners. I check what the person will do before I trust the title. Only consider postings dated 5–11 December inclusive. Unknown pay, eligibility or competition stays open for verification. No applicant counts are available here.

1 Sarvam Data Scientist, Evaluations | 17 Apr | 3–6 years
2 Sarvam Embedded Data Scientist | 17 Apr | 2–5 years
3 Sarvam Machine Learning Operations Engineer | 17 Apr | 3–5 years
4 Sarvam Platform Engineer, AI Infrastructure | 29 Jun | 5+ years
5 Sarvam Enterprise Sales Specialist, Document AI | 8 Dec | 6+ years in sales
6 Sarvam Software Development Engineer 3, Data Infrastructure | 11 Nov | 2–5 years
7 Sarvam Software Development Engineer 3, AI & Application Security | 2 Dec | 3–6 years
8 Tamara Associate Data Scientist, Builders Program | 27 Apr | fresh graduate, Emirati National
9 Tamara Senior Data Engineering Manager | 2 Nov | 4+ years managing teams
All posting dates are in 2026.
```

**Reply, summarized.** No immediate picks. Only 5 fell inside the date window, and it needed an experienced salesperson. The reviewer suggested daily alerts for graduate roles.

## 6. Review a single job from the desktop app

This is the reusable prompt built into **Copy for AI review**. The app appends the populated fields from the job and candidate profile. Review the clipboard before sharing it. This template is separate from the completed runs above.

```text
Assess this job from the evidence below. Mark unknowns explicitly. Use these seven sections:
1. Extracted fields (ready to paste into the Job Pipeline)
2. Fit score + reasoning
3. Competition estimate
4. Skills I'm missing + quick fixes
5. Tailored resume bullet suggestions (using only my real experience, never invent)
6. 120-word cold email / LinkedIn message to the recruiter
7. Verdict: APPLY NOW / APPLY LATER / SKIP
```

## 7. Repeat the exercise with actual submission history

For a future run, use [me.md](me.md), [now.md](now.md) and [told.md](told.md) as context. Hide the outcomes and any notes that reveal them.

```text
Here are ten saved jobs in capture order. Based on the information I had at the time, which would I go on to apply to? Return only the IDs or NONE. I’ll compare your choices with the submission dates afterwards.
```

Score that run with the application rules in [used.md](used.md). Keep those results separate from the title exercise.
