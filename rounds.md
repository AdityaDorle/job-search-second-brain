# Three passes over the same nine titles

I wanted to know how much of the job description I could predict from the title. The cost of a bad guess here is time spent opening a posting that rules me out in the requirements.

Three isolated model runs saw the same nine titles, companies and locations. Each could choose up to three IDs. The descriptions, app labels, previous answers and [answer key](used.md) stayed out of the prompts. Only the instructions changed. [Exact inputs and replies](prompts.md)

## What changed

| Round | Instructions available | IDs returned | Points |
| --- | --- | --- | ---: |
| 1 | My goal and role order | 8, 1, 2 | 8 / 10 |
| 2 | Added job function, seniority and a separate eligibility check | 8, 1, 2 | 8 / 10 |
| 3 | Also required a positive clue about hiring beginners | 8 | 10 / 10 |

A pick with an explicit beginner route earns +10. A pick whose description rules it out costs one point. A near or unclear case scores zero. An overlooked positive is a miss. With just one qualifying description, the maximum was ten.

## All nine, including the ones nobody picked

| ID | Title, shortened | R1 | R2 | R3 | What the description said |
| --- | --- | ---: | ---: | ---: | --- |
| 1 | Data Scientist, Evaluations | −1 | −1 | — | Minimum three years |
| 2 | Embedded Data Scientist | −1 | −1 | — | Minimum two years |
| 3 | Machine Learning Operations Engineer | — | — | — | Minimum three years |
| 4 | Platform Engineer, AI Infrastructure | — | — | — | Five or more years |
| 5 | Enterprise Sales Specialist, Document AI | — | — | — | Enterprise sales background required |
| 6 | Engineer 3, Data Infrastructure | — | — | — | Two to five years |
| 7 | Engineer 3, AI & Application Security | — | — | — | Three to six years |
| 8 | Associate Data Scientist, Builders Program | +10 | +10 | +10 | Fresh graduates can qualify on experience |
| 9 | Senior Data Engineering Manager | — | — | — | Four or more years managing teams |

The second change felt sensible and moved the score by exactly zero. The first run had already ignored managers and sales roles. It was spending both spare picks on jobs that left experience out of the title.

The third run left those two slots empty. That worked on this list. It could easily miss an ordinary title whose description welcomes freshers, which is why I kept the [next ten openings](checks.md) separate.

All three rounds found the one positive. None of the scores measures applications, interviews or offers.
