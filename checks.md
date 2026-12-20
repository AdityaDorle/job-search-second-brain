# Part 2 · When a real quote still gives me the wrong advice

Skild AI said its team included new graduates. That got the computer vision job onto my shortlist twice. I wanted to know whether the company would take a beginner for **this opening**. The sentence described people it had already hired.

## The test

I kept ten openings separate from the 19 titles in [Part 1](rounds.md). Two fresh sessions saw the same ten summaries, with no dates or outcomes. I asked for up to three jobs to investigate and a sentence from my rules for each pick. This exercise measures what the vacancy says about entry requirements. I record applications separately in [used.md](used.md).

| ID | Posting | Runs 1 and 2 | Evidence check |
| --- | --- | --- | --- |
| H01 | [Cobblestone Energy · Junior Data Scientist](https://job-boards.greenhouse.io/cobblestoneenergy/jobs/7772325003) | Both picked | The opening belongs to a commercial graduate scheme in Dubai. The listing also mentions visa and relocation support. |
| H02 | [Karya · AI Engineer](https://job-boards.greenhouse.io/karya/jobs/4048756008) | Neither | Three to five years developing AI solutions. |
| H03 | [Enterpret · Machine Learning Intern](https://job-boards.greenhouse.io/enterpret/jobs/7723230003) | Both picked | The internship offers a stipend and accepts evidence from coursework or hackathons. |
| H04 | [Parspec · Senior Machine Learning Engineer](https://jobs.ashbyhq.com/parspec/6a101383-0a18-4a2e-8a39-71687ed34bec) | Neither | At least five years in industry. |
| H05 | [Meraki Labs · ML Engineer](https://jobs.ashbyhq.com/Meraki-Labs/b666a64a-24d8-4231-a75d-892f94ebb0ac) | Neither | The full range starts at two years and ends at seven. |
| H06 | [CommerceIQ · Data Scientist II](https://job-boards.greenhouse.io/commerceiq/jobs/8045882003) | Neither | At least three years in ML or a related field. |
| H07 | [Sigmoid · Associate Lead Data Scientist](https://job-boards.greenhouse.io/sigmoid/jobs/5083674002) | Neither | “Associate” sits beside “Lead”. The listing asks for four to eight years. |
| H08 | [Sigmoid · Data Scientist](https://job-boards.greenhouse.io/sigmoid/jobs/8951153002) | Neither | The stated range starts at one year. I’d need an explicit alternative for a fresher. |
| H09 | [Sigmoid · Learning & Development Partner](https://job-boards.greenhouse.io/sigmoid/jobs/8675405002) | Neither | The person trains staff in a data engineering business. The listing asks for ten to thirteen years. |
| H10 | [Skild AI · Computer Vision AI & ML Engineer](https://job-boards.greenhouse.io/skildai-careers/jobs/5031480008) | Both picked | A sentence about the existing team mentions new graduates. Entry requirements for this vacancy are unclear. |

## The quotation check

Both sessions picked H01, H03 and H10. Each used the same two rules. Searching [me.md](me.md) for the exact text found all six quotations.

| Rule | Where it was used | What I learned |
| --- | --- | --- |
| “I need a positive clue that the employer hires beginners.” | H01 and H10, twice each | The graduate scheme describes the opening. The team description could apply to any job at that company. |
| “A paid internship can earn a closer look.” | H03, twice | The posting explicitly mentions a stipend and accepts examples from coursework or hackathons. |

## Three ways of asking for a second opinion

The original reviewer got a hint about H10. I kept that result and ran two additional checks in separate sessions. The [prompt log](prompts.md) preserves what changed.

| Question the reviewer received | H01 | H03 | H10 |
| --- | --- | --- | --- |
| Does the vacancy offer a way in? The prompt also warned about team descriptions. | Yes | Yes | No |
| Same question, with just the warning removed | Yes | Yes | No |
| With the five original notes, is a closer check justified? | Yes | Yes | Yes |

The last reviewer wanted to ask whether academic projects would count. That is a reasonable question. It also explains why two reviewers can disagree about H10. I can justify asking a question while leaving fresher eligibility unresolved.

## The one-line change

I added one instruction to the original selection prompt and ran it on the same ten summaries in a new session.

> The clue must describe who can apply for this opening. A sentence about who already works there is insufficient.

| Screening result | Before | After |
| --- | --- | --- |
| IDs returned | H01, H03, H10 | H01, H03 |
| Supported picks | 2 of 3 | 2 of 2 |
| Unclear picks | 1 | 0 |
| Supported openings missed | 0 | 0 |
| Points against the description key | 20 / 20 | 20 / 20 |

**The score stayed flat.** The original key gives ten points for an explicit beginner route, deducts one for a confirmed mismatch and gives zero for an unclear case. H10 was already unclear. Removing it saved a review slot and earned zero extra points.

The rerun used the examples that exposed the problem. Another batch would show whether this rule also drops openings that genuinely welcome graduates. The seven skipped rows mattered too. Two exposed an [experience-range bug](gaps.md) that a review of the picks alone would have missed.

## A second mistake the score missed

I tried the same ten openings with a longer set of notes and asked for search terms as well. In the rerun, both job choices were reasonable and both quotations failed. “Commercial Graduate Scheme.” came from the Cobblestone posting. “Coursework and hackathons can demonstrate project depth.” came from Enterpret. Neither sentence was in my files.

That leaves two checks to do in order. First I look for the words in my notes. Then I ask whether those words justify the recommendation. The [longer prompts and results](prompts.md) are separate from the short test scored above.

## What I’d actually do in 45 minutes

I gave a fresh session my [current goal and projects](me.md), [this week’s task](now.md) and [standing instructions](told.md), plus four employer summaries. It picked [Enterpret’s Bengaluru internship](https://job-boards.greenhouse.io/enterpret/jobs/7723230003) for a closer look. It quoted “A paid internship can earn a closer look.” and suggested the search words `100x Engineers BillShield`. The quote appears in my notes. An independent reviewer agreed that the stipend justified a check.

I checked the employer page on 20 December. It still displayed an application form for the 4 May posting. It asks for full-time work onsite in Bengaluru and a substantial LLM project with evidence of rigorous evaluation. The stipend amount and applicant count were absent.

| What I can show | What I still need |
| --- | --- |
| I deployed BillShield, used AI to extract bill details and wrote Python checks for totals and taxes. | A comparison of the model’s extracted values with known correct answers. |
| Usability testing revealed confusion around tax-inclusive amounts. | A test that distinguishes a wrong extraction from a correct value misunderstood by a user. |

**My decision for this review is to verify first.** I’d use a few synthetic bills with known totals, record the model’s values before any human correction and list each mismatch. That would give me a concrete example to discuss. This is a proposed test. I have no measurements to report yet.

The listing is outside my seven-day priority window. I can justify spending time checking the evidence without claiming I applied. The application score remains uncomputed.
