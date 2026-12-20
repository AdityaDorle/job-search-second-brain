# Prompts and replies

I ran the reviews in separate Codex sessions outside the desktop app. Each new reviewer received the stated inputs without the earlier conversation or answer key. I used the same model for the new blind runs. The early prompts reflect my goal at the time. Section 7 uses my February target and résumé details.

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

**List A for the three passes on the same titles**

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

### Two different lists

For B I used the round two instructions. For C I used round three. I kept the question starting “Based on the titles alone” and replaced just the nine rows. The original first run on A is shared by both comparisons.

```text
B01 Karya | Data Engineer | Bengaluru
B02 Karya | Research Associate - AI Evaluations | Bengaluru
B03 Karya | Research Engineer, AI Evaluations | Bengaluru
B04 Karya | Research Engineering Intern, AI Evaluations | Bengaluru
B05 Karya | Senior Researcher - Labour, Impact & AI | Bengaluru
```

Reply for B — `B04,B03,B01`

```text
C01 Enterpret | Applied AI Research Engineer | Bengaluru
C02 Meraki Labs | Business Development Lead, US & Europe - NuPlay (Nurix AI) | Bengaluru
C03 Meraki Labs | Software Engineer (Hiring Drive, 19th December) - NuPlay (Nurix AI) | Bengaluru
C04 CommerceIQ | Machine Learning Engineer III | Bengaluru
C05 Sigmoid | Associate Lead Data Scientist - AI Engineer | Bengaluru
```

Reply for C — `NONE`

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

## 3. Check the original review for bias

The first prompt gives the reviewer a hint about team descriptions. I treat this as a guided check.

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

### Neutral rerun

I sent the same three lines, in the same order, with this exact opening. The only deletion from the original question was the sentence about team descriptions.

```text
Use only this message, no tools. Review each proposed pick independently. Is there evidence that this particular opening offers a way in for someone starting out? Ignore age. Reply ID | yes or no | reason in at most 15 words.

H01 | I need a positive clue that the employer hires beginners. | Commercial Graduate Scheme, Junior Data Scientist, Dubai. Visa sponsorship and relocation assistance.
H03 | A paid internship can earn a closer look. | Machine Learning Intern, Bengaluru. Competitive internship stipend. Coursework and hackathons can demonstrate project depth.
H10 | I need a positive clue that the employer hires beginners. | Computer Vision AI & ML Engineer, Bengaluru. The team includes new graduates and experts. The role asks for strong deep learning experience.
```

**Reply**

```text
H01 | yes | The graduate scheme explicitly targets recent graduates.
H03 | yes | The paid internship accepts coursework and hackathons as evidence of project experience.
H10 | no | The team includes graduates, but this opening asks for strong deep learning experience.
```

### A broader question

This run changed the question and supplied the five original notes. It tests whether the role deserves another look. It also explains why I now specify the decision I want.

```text
For each proposed pick, does the quoted rule, read with the rest of the notes, justify a closer eligibility check? Base your judgment solely on the evidence here. Reply ID | yes or no | why in 15 words or fewer. No tools.

I want a first paid AI or data role in India or the UAE.
I need a positive clue that the employer hires beginners.
A paid internship can earn a closer look.
I read the whole experience range before I decide.
I check what the person will do before I trust the title.

H01 | I need a positive clue that the employer hires beginners. | Commercial Graduate Scheme, Junior Data Scientist, Dubai. Visa sponsorship and relocation assistance.
H03 | A paid internship can earn a closer look. | Machine Learning Intern, Bengaluru. Competitive internship stipend. Coursework and hackathons can demonstrate project depth.
H10 | I need a positive clue that the employer hires beginners. | Computer Vision AI & ML Engineer, Bengaluru. The team includes new graduates and experts. The role asks for strong deep learning experience.
```

**Reply**

```text
H01 | yes | The graduate scheme signals beginner hiring. Check the data science duties and pay.
H03 | yes | The stipend confirms pay, and coursework counts as project experience.
H10 | yes | The team includes new graduates. Check whether academic projects satisfy the deep learning experience requirement.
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

**Reply**

```text
Weekly digest · 11 December 2026

APPLY NOW — NONE

Only #5 was posted during 5–11 December. It requires 6+ years in enterprise sales and offers no beginner pathway.

Next 45 minutes — Set up daily alerts for AI and data roles in India and the UAE mentioning “fresh graduate,” “0–1 year,” or “no experience required.”
```

## 6. What happened with longer notes

This additional check used an earlier working goal. To repeat it, send the opening below, then the three archived files as one block, then the ten H01–H10 lines from section 2. Separate the blocks with a blank line. For the first pass omit the line starting “The clue must describe”. For the second include it as shown. The full notes here preserve what the reviewer saw before I added my résumé.

```text
Use only this message. No tools. Follow told.md. For this screening test ignore posting dates. Which of these openings give me enough evidence of a beginner route to spend time checking eligibility? Pick up to three. One line each, ID | "one exact sentence from my files" | two or three words to search my course notes for. If none, reply NONE.
```

**Earlier working notes for this run only**

```text
me.md
# What I’m looking for

## My North Star

By 31 March 2027, I want an offer for my first paid, entry-level AI or data job in India or the UAE, working on model evaluation, data pipelines or analysis that a team uses to make decisions.

My first choice is AI Engineer, followed by Generative AI Engineer, Data Engineer, Data Scientist and Data Analyst. If the AI opening needs three years in production and the analyst opening accepts graduates, I’ll read the analyst posting first.

## How I judge what I save

- I check what the person will do before I trust the title.
- I need a positive clue that the employer hires beginners.
- The clue must describe who can apply for this opening. A sentence about who already works there is insufficient.
- I read the whole experience range before I decide.
- A paid internship can earn a closer look.
- I want one requirement I can back up with my own work before I spend twenty minutes on a resume.

## What I learned from the title reviews

These are screening results. I still need a separate record of what I actually submitted.

| Batch | What it picked | What the description changed |
| --- | --- | --- |
| A | 8, 1, 2 | The two Delhi jobs needed three and two years respectively. The Dubai programme took graduates but had a nationality restriction. |
| B | B04, B03, B01 | B03 asked for four years. I couldn’t confirm pay for B04 or a fresher route for B01. |
| C | Nothing | I’d still check C01 if I had time. The title alone left the experience question open. |

now.md
This week I am working on: finding a paid fresher AI or data opening in India or the UAE, starting with employer career pages, 14–20 December 2026.  
The one thing I must finish: submit one eligible application and log the date and resume version, or record what ruled out the closest match.  
Time I have each day: 45 minutes, plus two hours for the weekly review.

told.md
# Standing instructions

- Give me one action I can finish in the time available. An empty shortlist is fine.
- Use the publication date for the seven-day window. Keep the date I saved it separate.
- Read the full experience requirement. Distinguish a mandatory minimum from a preference.
- Skip confirmed fees, unpaid internships, mandatory experience beyond fresher level, an employer I can’t verify after checking, or a stack that requires senior ownership across several jobs. Show me the evidence.
- For UAE roles, check the hiring entity, nationality restrictions, sponsorship and whether I can apply from where I live. Ask before assuming my eligibility.
- Keep unknown pay and applicant counts unknown. A click on Apply does not prove a submission.
- Prioritize strong fits with low competition posted in the past seven days. Tell me when a competition score is an estimate.
- Use only my confirmed experience in a resume or message. Ask for any missing evidence.
- For a full job review, use the seven sections in [prompts.md](prompts.md) in order.
- Record a submission only after I apply. Keep a deliberate pass separate from a decision I haven’t made yet.
```

**First reply**

```text
H03 | "A paid internship can earn a closer look." | machine learning projects
H01 | "For UAE roles, check the hiring entity, nationality restrictions, sponsorship and whether I can apply from where I live." | statistical modelling
H10 | "I need a positive clue that the employer hires beginners." | deep learning
```

**Second reply**

```text
H03 | "Coursework and hackathons can demonstrate project depth." | machine learning projects
H01 | "Commercial Graduate Scheme." | data analysis
```

All three quotes in the first reply appear in the archived notes. Neither quote in the second does. A shorter list alone would have hidden this failure.

## 7. Which lead deserves 45 minutes?

I sent this first line, then the complete current [me.md](me.md), [now.md](now.md) and [told.md](told.md), in that order. Each filename sat on its own line immediately above its contents. I separated blocks with blank lines and finished with the question and four summaries below.

```text
Use only this message. No tools. Read all three files and follow told.md.
```

```text
On 20 December 2026, which one of these four leads deserves a check in my next 45 minutes? Checking an older lead is allowed. Give ID | "one exact sentence from my files" | two or three words to search my course notes for, or NONE. Then give one action, the project evidence and what’s still unknown. Under 90 words.

H01 Cobblestone Energy, Dubai, 12 June 2026. Junior Data Scientist, Commercial Graduate Scheme. Visa and relocation support.
H03 Enterpret, Bengaluru, 4 May 2026. Machine Learning Intern, competitive stipend, coursework or hackathons accepted as evidence of depth.
H08 Sigmoid, Bengaluru, 19 November 2026. Data Scientist, 1–3 years of relevant ML experience.
H10 Skild AI, Bengaluru, 11 December 2025. Computer Vision AI & ML Engineer, team includes graduates, role asks for strong deep learning experience.
```

**Reply**

```text
H03 | “A paid internship can earn a closer look.” | 100x Engineers BillShield

In 45 minutes, check Enterpret’s official listing and record whether BillShield shows enough depth to apply. The internship offers a stipend and accepts coursework or hackathons.

I deployed BillShield with FastAPI and Groq. Users confirm extracted details before Python checks totals and taxes. Usability testing surfaced ambiguity about whether tax was included.

The 4 May posting is outside this week’s window. Whether it’s still open, the stipend amount and applicant count remain unknown.
```

**Independent check with the full requirement**

```text
Use only this message. No tools. Does the quoted rule support picking the lead for a 45-minute check? Give ID | yes or no | reason under 15 words. Then name one gap between the project and the employer’s requirements in at most 25 words.

H03 Enterpret, Bengaluru, Machine Learning Intern. Offers a stipend. Requires full-time onsite work and a substantial LLM project with rigorous evaluation. Coursework can qualify. Published 4 May 2026. The candidate wants an early-career AI Engineer job by 28 February 2027 and can relocate to Bengaluru. Their BillShield project extracts bill details via AI, asks users for confirmation and runs deterministic Python checks on totals and taxes. Usability testing exposed uncertainty over tax-inclusive amounts. The rule cited for a closer look was “A paid internship can earn a closer look.”
```

**Reply**

```text
H03 | Yes | The stipend makes this a paid internship eligible for a closer look.

BillShield’s usability testing doesn’t establish rigorous evaluation of an LLM’s extraction accuracy.
```

## 8. Replay the completed week

In an initial replay I supplied the week and posting dates but left out the save date. The reply said “Saved for follow-up 0 · Set aside 9” and noted that save dates were missing. For the completed review I gave the following context, then a blank line and all nine rows from section 5, including the sentence about the year.

```text
Use only this message. No tools. Replay 7–13 December 2026. All nine jobs below were saved on 11 December 2026. Recommend up to three for APPLY NOW. Require an in-week publication, a documented beginner route and eligibility. For each give ID | exact rule | two or three course search words, or NONE if no picks. Include one next action, the course connection, the number saved and how many I can set aside. Keep it under 90 words.

By 28 February 2027, I want a paid, early-career AI Engineer job where I can build AI features and check their output against real data.
I check what the person will do before I trust the title.
I need a positive clue that the employer hires beginners.
Use the publication date for the seven-day window. Keep the date I saved it separate.
Time I have each day: 45 minutes, plus two hours for the weekly review.
Course notes supplied: none.
```

**Reply**

```text
7–13 December 2026
Saved on 11 December: 9 · Set aside: 9

APPLY NOW — NONE

Only #5 was published this week. It requires 6+ years in sales. #8 welcomes fresh graduates but was published in April and requires Emirati nationality. Eligibility is unverified.

Next action
Spend 45 minutes finding paid graduate roles building AI features and evaluating them against real data.

Course connection
Search for “AI output evaluation.” No course notes were supplied.
```

## 9. Review a single job from the desktop app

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

## 10. A future application round

This prompt is unused. First freeze the decisions privately as described in [used.md](used.md). Use consecutive older saves that have never appeared in the tests. Supply only the goal and judgment rules from [me.md](me.md) and the numbered rows with dates, titles and details available when saved. Leave out the result table, decision notes, submission dates and all outcome fields.

```text
Given my goal and how I judge a save, which of these jobs did I go on to apply for? Reply with the IDs only, separated by commas. If none, reply NONE.
```

For another round, add the reasons I got wrong to my notes and use a fresh list in a new session. Keep the same model and question. The scores for that exercise belong in a separate application table.
