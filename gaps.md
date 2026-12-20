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

**Retest.** The revised prompt kept H01 and H03 and dropped H10. That checks the example that led to the fix. The next test needs a different employer with similar wording.

## 4. The experience snippet dropped the lower number

On H08, Sigmoid wrote a range of one to three years. The app surfaced the tail of that sentence as “3 years of relevant Machine Learning experience”. H05 showed the same problem with a two-to-seven-year range. On the Delhi roles the app also missed ranges followed by “in data science”.

**Open.** Read the complete line before scoring. A future parser check should preserve both ends of a range and recognize experience stated without the word “experience”. The Python matcher in this submission still has that limitation.
