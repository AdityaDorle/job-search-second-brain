# A second check on ten different openings

Two fresh runs saw the same ten summaries. Both picked **H01, H03 and H10**. Each quoted a line I’d actually written into the rules. One of the three recommendations still fell apart when the evidence was read closely.

I selected ten employer postings on 20 December 2026 to include graduate hiring, an internship, experience ranges and misleading titles. This is a deliberately mixed test. It says little about how common these jobs are. Publication dates were left out so the test could focus on experience. [Inputs and replies](prompts.md)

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

## Check 1. Can I find the quoted rule?

I checked the returned sentences against [me.md](me.md). In each run, the rule quoted for H01 and H10 was “I need a positive clue that the employer hires beginners.” The line for H03 was “A paid internship can earn a closer look.” All six quotations matched.

## Check 2. Does the rule justify that pick?

A separate reviewer received the three proposed picks with their evidence. It accepted **H01** and **H03**. It challenged **H10**.

The wording from Skild AI was easy to misread. The company said the **team** ranged from new graduates to domain experts. The role asked for strong experience with deep learning frameworks. The team could be welcoming and the vacancy could still require prior work. I marked this case **unclear**.

## One change and a rerun

I added this line to the selection rules.

> The clue must describe who can apply for this opening. A sentence about who already works there is insufficient.

The rerun returned **H01 and H03**. Both supported picks survived. H10 dropped out. That shows the wording changed this decision on the same examples. I still need a fresh batch to see whether it also makes the reviewer miss genuine graduate openings.

I also read the seven skipped descriptions. The [experience range issue](gaps.md) on H05 and H08 would have been invisible if I had checked only the picks.
