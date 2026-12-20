# What counts as an application?

I count a job as used when I submit an application. Opening a link, adding a job to the pipeline or sending a question about eligibility each tells me something different. Even a rejection counts as evidence of a submission.

**Current result — unscored.** I have nine saved jobs from 11 December 2026. The app snapshot contains no pipeline entries for them, and I have no separate application history to check. I can’t infer a pass from an empty field.

## How I’ll record a decision

| Value in `application_outcome` | What it means | What I keep |
| --- | --- | --- |
| `submitted` | I submitted the application | `applied_on`, a matching job reference and private confirmation |
| `passed` | I deliberately decided against it | `decision_on` and a brief `decision_reason` |
| `pending` | I’m still deciding | The next action in my private pipeline |
| `unrecorded` | I can’t reconstruct the decision | Blank dates until I can verify it |
| `outside study` | A public example collected for screening | No inference about my own activity |

Before a personal test I’ll take consecutive older saves, lock the outcomes, then hide them and their dates and reasons from the reviewer. A recommended submission earns ten points. A recommended deliberate pass loses one. A submission the reviewer missed gets its own line. I’ll divide by ten times the number of confirmed submissions only when that number is positive. Pending, unrecorded and comparison rows stay out of the score.

## Where the 29 rows came from

[The CSV](saved.csv) separates `captured_on` from the employer’s `published_on`. The first nine rows came from my app. Row 5 preserves the sales posting removed on the second pull. B01–C05 are ten public examples for the [title reviews](rounds.md). H01–H10 are ten other public examples for [the independent check](checks.md). Both comparison sets were collected from employer feeds on 20 December. The app labels reflect the original captures. A listing can change after capture.

I keep contact information, full confirmation emails and private tracking links out of this public file.

## A different question the descriptions can answer

For screening, **yes** means the vacancy gives beginners an explicit route in, such as a graduate scheme or a paid internship. **No** means the job requires experience above zero without a stated alternative, or the work falls outside my target. **Unclear** covers missing evidence, including unconfirmed internship pay. These labels describe the vacancy. I check my own experience and eligibility separately.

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

Row 8 is a useful reminder. The graduate programme passes the experience check. I still have to resolve the nationality restriction. Sponsorship alone would leave that question open.
