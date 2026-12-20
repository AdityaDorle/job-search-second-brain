# Where the shortlist went wrong

## 1. The freshest listing was in sales

The first Sarvam pull on 11 December returned seven matches. The one posted three days earlier was **Enterprise Sales Specialist, Document AI**. Reading the requirements settled it. The person would carry a sales target and needed six or more years in enterprise sales.

**Change.** Read the job function before counting matches on “AI”. The app’s title filter now excludes sales wording.

**Retest.** On the next pull, the same board returned 48 openings and six matches. The sales listing dropped out. The other six stayed. The saved copy is row 5 in [saved.csv](saved.csv). This checks one concrete exclusion.

## 2. A neutral title looked junior twice

The first two title reviews picked both Delhi data scientist roles. The minimums were three years for evaluations and two for the embedded role. Excluding managers had done nothing for either one.

**Change.** “I need a positive clue that the employer hires beginners.”

**Retest.** The third review dropped both Delhi jobs. This was the same list, so I tried the rule on [ten other openings](checks.md).

## 3. A real quote backed a weak recommendation

Skild AI described a team that included new graduates. Both reviewers who picked H10 could quote a genuine rule from my notes. The paragraph was about colleagues. The requirements for the opening asked for strong experience with deep learning frameworks.

**Change.** “The clue must describe who can apply for this opening. A sentence about who already works there is insufficient.”

**Retest.** After the change the picker kept H01 and H03 and dropped H10. Both scores were 20/20 because H10 was unclear. The first reviewer had a hint. A [neutral rerun](checks.md) reached the same answer without the hint, while a reviewer asked if the job deserved a second look would still have opened it. I now distinguish a reason to investigate from evidence that I qualify.

## 4. The experience snippet dropped the lower number

On H08, Sigmoid wrote a range of one to three years. The app surfaced the tail of that sentence as “3 years of relevant Machine Learning experience”. H05 showed the same problem with a two-to-seven-year range. On the Delhi roles the app also missed ranges followed by “in data science”.

**Change.** The matcher now reads both ends of a range and flags a positive lower bound for review. It also recognizes wording such as “2–5 years in data science”. It leaves the final eligibility decision to me.

**Retest.** The new cases cover “1 - 3”, “2 to 7”, a zero lower bound, a second requirement in the same posting and an unrelated sentence about the age of a team. All nine discovery tests passed. A phrase like “experience preferred” still needs a human reading. The original capture labels in [saved.csv](saved.csv) are preserved.

## 5. The right job came with the wrong quotation

A longer prompt returned two suitable openings, then cited the employers’ words as if I’d written them. I could find neither sentence in my files.

**Change.** Check the text of a quotation against my notes before judging whether it explains the pick.

**Retest.** The [BillShield review](checks.md) quoted a sentence that actually appears in [me.md](me.md). A second reviewer agreed that it supports checking the internship. The reviewer also caught a gap I’d need to address. Watching someone use the interface tells me very little about how accurately the model read the bill.

## 6. Zero recommendations looked like zero saves

The first end-of-week replay said “Saved for follow-up 0” because the prompt had publication dates and no capture date. I wanted the digest to keep all nine saves visible.

**Change.** I supplied the actual 11 December capture date and asked for the total saved separately from the number set aside. The [updated digest](digest.md) reports both counts. Nine were saved and all nine were set aside for that week.
