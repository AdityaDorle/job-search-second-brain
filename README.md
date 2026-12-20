# Job Search Second Brain

[100xEngineers · Cohort 8 · Module 2 · Assignment 2 · Signal from noise](https://100x-curriculum.vercel.app/c8/module-2/lecture-16-deriving-harness-engineering/card)

The newest job in my first batch had “AI” in the title. It also asked for six years in enterprise sales.

I have 45 minutes a day for my job search. I want an AI Engineer job by the end of February 2027. If I spend half that time on openings I can’t apply for, I’m left with about twenty minutes to explain why someone should hire me.

I built a small Windows app to keep the original posting, the evidence I checked and my next action together. The notes in this repository are the part I use to decide where those twenty minutes go.

## What I learned

**A title can hide the most important number.** Two Delhi data scientist jobs made the first shortlist. One required three years, the other two. Asking for a sign that the employer accepted beginners left one graduate programme in Dubai. It had a nationality restriction. [See the nine jobs and the two follow-up lists](rounds.md).

**Even an accurate quote can point to the wrong job.** A company said it employed new graduates. The sentence described its existing team. When I asked for evidence about the vacancy itself, the shortlist fell from three to two. The points stayed at 20 out of 20 because the uncertain job was already worth zero. [See the second opinion and rerun](checks.md).

**I also tried the notes on my own work.** An internship asked for a substantial AI project that had been evaluated carefully. I could explain how BillShield checks totals and taxes, and how users can confirm the extracted details. I still needed to show how often the model extracted the right values before anyone corrected them. That’s a more useful next step than adding another technology to my resume.

## What the scores cover

I have nine saved jobs from 11 December and twenty other public postings collected for comparison. The scores measure how well the reviews identified openings that welcomed beginners. **My actual application history is unavailable, so the personal results are unscored.** A blank submission date tells me nothing about whether I passed on a role.

| Assignment | Where to look |
| --- | --- |
| Part 1 · My judgment | [My goal and evidence](me.md) · [This week](now.md) · [Standing instructions](told.md) · [Title reviews](rounds.md) |
| Part 2 · Checking a recommendation | [Before and after](checks.md) · [Mistakes and fixes](gaps.md) |
| Part 3 · A finished week | [7–13 December digest](digest.md) |
| Evidence | [29 postings](saved.csv) · [What I count as used](used.md) · [Prompts and replies](prompts.md) |

I followed the [professor’s example](https://github.com/Siddhant-Goswami/second-brain-example) for the file structure and evidence log. I used separate Codex sessions to review the postings and check the recommendations. The app itself runs locally and never sends the contents of my database to a model.

## The Windows app

The app uses Python, Tkinter and SQLite. Saved records are available offline. Refreshing employer boards needs an internet connection.

## Run it

1. Download and extract this repository, or clone it with Git. Choose a folder where you can save files.
2. Use Python 3.9 or newer with Tcl/Tk. The app uses the Python standard library, so you can skip the package-install step.
3. Double-click **Launch Job Search.cmd**. In the **Find jobs** window, click **Refresh employer feeds** to collect the first batch.

To clone and run it from PowerShell, open the folder where you keep your projects and run the commands below.

```powershell
git clone https://github.com/AdityaDorle/job-search-second-brain.git
cd job-search-second-brain
py -3 app.py --discover
```

Use `py -3 app.py` to open the pipeline directly. If the launcher closes before a window appears, run `py -3 app.py --discover` from the project folder to see the error. Running `py -3 -m tkinter` should open a small test window. If it reports that Tkinter is missing, enable Tcl/Tk in your Python installation.

## Walk through one job

1. **Set your preferences.** In the main window, open **Profile & targets**. Enter the skills you can demonstrate, the locations you would accept, and your salary and visa requirements. The role order is editable. Keep the `>` separator between role names.
2. **Find a posting.** Open **Find jobs → To review**. Select a row to read the description, source, publication date when available, and wording behind its experience label. Use **Open original** to check the employer’s current listing.
3. **Decide what needs checking.** For example, a listing titled *Junior Data Analyst* might ask for “3+ years of experience.” That wording puts it under **Check experience**. Read the surrounding sentence. A mandatory requirement and a preferred qualification call for different decisions.
4. **Track the role.** Click **Review in pipeline**. It creates a **Found** record with the screen set to **Verify**. Add your evidence, score the role, and give yourself one concrete next action, such as “Ask whether the Dubai team considers graduates currently in India.” Opening the same capture again takes you back to that record.
5. **Log what happened.** After submitting, set **Status** to **Applied** and enter **Applied on**. When a recruiter replies, enter **First response on**. The weekly review uses those dates, so a Friday application and a Monday reply appear in their respective weeks.

## Where the jobs come from

| Source | How to use it |
| --- | --- |
| Employer boards on Ashby or Greenhouse | Click **Refresh employer feeds**. Sarvam, Careem and Tamara are configured on first launch. **Sources → Add employer board** accepts a company, provider and board slug. For example, the slug in `jobs.ashbyhq.com/sarvam` is `sarvam`. |
| Instahyre, Cutshort, Wellfound and GulfTalent | The **Sources** tab opens these portals in your browser. Use **Paste a posting** to save a role you find there. Include the company, title, discovery source, original URL and description. |
| Other careers pages or community posts | Use the same paste form. Prefer the employer’s posting URL when several sites carry the same requisition. |

Automatic discovery uses a fixed set of title and location terms. A listing that says only “Remote” can be missed even if the employer hires in India. You can capture it manually once you have checked the location policy.

**Refresh history** shows how many posts each board returned, how many matched, and how many were new. Zero matches can be a successful refresh. **Left feed** means a posting was absent from that board’s latest successful set of matches. Check the original before assuming it has closed. If a refresh fails, the last successful results remain available.

The inbox recognizes common tracking parameters on a posting URL. Two sites with different URLs for the same vacancy can still produce separate captures. Refreshes update the inbox description and preserve the notes you have edited in the pipeline.

## How ranking and scoring work

**The inbox decides what to read first.** It puts explicit early-career signals first, then considers your role order, the number of recognized skill terms shared with your profile, and the source’s publication date. Senior titles have their own view. A keyword match is a reason to open the description. You decide whether you have evidence for the skill.

**The pipeline decides what to apply to first.** You assign points in four categories. The total appears when all four are filled in.

| Fit component | Points | Evidence to look for |
| --- | ---: | --- |
| Skills match | 40 | Mandatory skills you can demonstrate in a project, internship or work sample |
| Fresher access | 25 | Explicit graduate eligibility, a range starting at zero, or an accepted substitute for experience |
| Learning value | 15 | A concrete deliverable, technical feedback and exposure to testing, deployment or evaluation |
| Salary and location | 20 | Pay on a comparable basis and a work location you can accept |

Competition is an estimate from 1 to 5. It uses portal reach, applicant signal, posting age, application route and role visibility. The score needs three signals. **Apply first** needs four. When a board hides the applicant count, leave that field blank. A label such as “25+” belongs in the source-count field as written.

With the default settings, **APPLY NOW** needs a fit score of at least **75**, competition of **2 or less**, and a publication date within the last seven calendar days, including today. The job must also have a URL, a confirmed target country, a clear screen and an open application status. For UAE roles, record employer verification, sponsorship fit and whether you can apply from your current location. A passed deadline or confirmed failed screen produces **SKIP**. Other open jobs stay at **APPLY LATER** while you gather the missing information.

## The rest of the workspace

| Tracker | What to keep there |
| --- | --- |
| **Company Radar** | Employers worth revisiting, their careers pages and hiring contacts. Set the last-checked date and a revisit interval to get a next-check date. |
| **Skills Gap Tracker** | One row per skill you want to track. Add mandatory skill tags to saved jobs with URLs. The tracker counts exact tags, so `Spark` and `PySpark` stay distinct. |
| **Resume & Outreach Vault** | Resume versions, project evidence, referral contacts and message drafts. Give each personalized email or LinkedIn message its own row and enter **Sent on** after sending it. |
| **Interview Prep Bank** | Your answers, weak spots and next practice date. Six starter questions cover SQL, Python, ML, GenAI/RAG, system design and case studies. |
| **Weekly Review Log** | Start a row with a Monday date. It counts applications, first replies and dated outreach for that week. The default targets are ten applications and five personalized messages. |

**Export this view** saves the visible discovery list as Markdown in its current order. **Copy for AI review** in the pipeline copies the selected posting and your populated profile fields to the clipboard. You choose where to paste them. The prompt asks for a fit assessment, missing skills, evidence-based resume suggestions, a recruiter message and a verdict.

## Data and backups

On first launch, the app creates `data/job-search.sqlite3` beside the source files. It contains your profile, captures, application history, contacts and notes. The repository includes blank profile fields, reusable templates and practice questions in `starter.json`. Each new installation starts its own database.

Use **Back up database** in the main window to save a consistent SQLite copy. To inspect a backup without replacing your current records, make a copy of the backup and open that copy with the following command.

```powershell
py -3 app.py --database "C:\Backups\job-search-review-copy.sqlite3"
```

The app opens that file for editing. To restore the default workspace, close all app windows, keep a separate copy of your current database, and put the chosen backup at `data/job-search.sqlite3`.

## Code and tests

| File | Responsibility |
| --- | --- |
| `app.py` | Main window, record editors, pipeline views and backups |
| `tracker.py` | SQLite records, field validation, fit scoring and weekly totals |
| `discovery.py` | Employer feeds, matching rules, capture history and duplicate handling |
| `discover_window.py` | Discovery inbox, source controls and shortlist export |
| `starter.json` | Tracker fields, default preferences and first-run content |

Run the discovery tests from the project folder.

```powershell
py -3 -m unittest -v test_discovery
```

The tests use temporary databases and sample postings. They cover repeat imports, a failed refresh, a job leaving and reappearing, an imported job that already has your notes, and experience ranges such as “1–3 years” or “2 to 7 years”.

The app’s capture and ranking workflow draws on Varun’s *Second Brain* project. [Original repository](https://github.com/varunb1996/Second-Brain)
