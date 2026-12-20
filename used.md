# What counts as used?

A saved link tells me I noticed an opening. I need a different record to say I applied. For that I want the same job URL in my pipeline, a submission date on or after the capture date, and a submission I can check against a receipt or an employer portal. The receipt stays private.

The December snapshot had nine saved links and no pipeline entries. There’s no application outcome to score for those nine. A blank date could mean I was still deciding, I ran out of time, or I applied elsewhere and never logged it.

## What I could test with these records

I hid the descriptions and asked which titles were worth opening for a fresher. Then I read the requirements. A **yes** means the opening itself explicitly gave a beginner a way in, including a graduate scheme or paid internship. A hard experience floor above zero without a stated alternative earns **no** for this exercise. **Unclear** means the evidence falls short either way.

This tests one part of screening. Someone can meet the experience requirement and still be unable to apply. Row 8 is exactly that kind of question.

| ID | Original posting | Evidence from the saved description | Beginner route |
| --- | --- | --- | --- |
| 1 | [Sarvam · Data Scientist, Evaluations](https://jobs.ashbyhq.com/sarvam/7c42207a-bb56-413c-839f-9ad692df840e) | 3–6 years, including production work with LLMs | No |
| 2 | [Sarvam · Embedded Data Scientist](https://jobs.ashbyhq.com/sarvam/dc047f4f-97be-4bb3-a9f1-cebbfc4de3e6) | 2–5 years in data science or a related field | No |
| 3 | [Sarvam · Machine Learning Operations Engineer](https://jobs.ashbyhq.com/sarvam/e7f783e8-6378-4158-97d5-48a397a91698) | 3–5 years and a system running in production | No |
| 4 | [Sarvam · Platform Engineer](https://jobs.ashbyhq.com/sarvam/fcb15601-6440-41f7-aa79-b9992057a4b2) | 5+ years building infrastructure or platform software | No |
| 5 | [Sarvam · Enterprise Sales Specialist](https://jobs.ashbyhq.com/sarvam/bb8bcab4-3981-4b0b-b03f-100fb3d52c31) | Six or more years of enterprise sales | No |
| 6 | [Sarvam · Data Infrastructure](https://jobs.ashbyhq.com/sarvam/98a3eeee-68b8-4555-bdc6-3dd683980343) | 2–5 years building and running production systems | No |
| 7 | [Sarvam · AI & Application Security](https://jobs.ashbyhq.com/sarvam/327d0c5d-b58f-4ed3-8df7-555b7ee39a91) | 3–6 years in security | No |
| 8 | [Tamara · Associate Data Scientist](https://job-boards.eu.greenhouse.io/tamara/jobs/4849506101) | Fresh graduates qualify on experience. The title specifies Emirati nationality. | Yes |
| 9 | [Tamara · Senior Data Engineering Manager](https://job-boards.eu.greenhouse.io/tamara/jobs/5017252101) | 4+ years managing engineering teams | No |

## Reading the data

[The CSV](saved.csv) holds the nine saved postings from 11 December 2026 and ten comparison postings read from employer feeds on 20 December. Those dates record when the data was collected. The employer’s publication date has its own column. Links can expire. The evidence notes preserve the deciding details from each snapshot.

Rows 1–9 came from the app. Row 5 survives in the history because the first filter let it through. Rows H01–H10 were read separately for [the check](checks.md). They were never part of the nine-job inbox.

## How I’ll score actual use

For a later application test, keep a dated list of recommendations before revealing any outcomes. Mark **submitted** with a date and a private verification trail, **passed** with a reason, or **pending** if the decision is still open. Count a selected submission as +10, a selected deliberate pass as −1 and an unresolved case as unscored. List any submissions the shortlist missed. A recruiter’s rejection still means I applied.
