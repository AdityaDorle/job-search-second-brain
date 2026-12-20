# Job Search Second Brain

The newest job in my first batch had “AI” in the title. It also asked for six years in enterprise sales.

That’s the problem I wanted to work on for **Assignment 2, Signal from noise**. I have about 45 minutes a day to look for early-career AI and data roles in India and the UAE. If I spend the first half of that time opening jobs I can’t apply for, I have very little left to tailor an application.

**Can I tell which jobs give a fresher a way in before I read every description?**

## What happened when I tried it

On 11 December 2026, two pulls saved nine distinct postings. The first title review picked three. Two of those jobs asked for several years of experience. Once I asked for a concrete sign that the employer hired beginners, the shortlist fell to one. It was a graduate programme in Dubai with a nationality requirement.

A second batch exposed a different mistake. A company mentioned new graduates in a paragraph about its team. The reviewer took that as evidence about the vacancy. I changed one line in my notes and ran the same ten examples again. [See which pick disappeared](checks.md).

I can check the experience requirements against the original postings. I don’t have a submission history for this batch, so the scores here measure how well the shortlist identified a route in for beginners. Whether it predicts where I’ll apply is still open.

## Read the assignment

| My working notes | What I use them for |
| --- | --- |
| [me.md](me.md) | The job I want and how I decide which openings to read |
| [now.md](now.md) | What I want to finish this week and the time available |
| [told.md](told.md) | What to check before recommending a job or drafting a message |
| [gaps.md](gaps.md) | Where a recommendation went wrong, what changed and what still fails |

| Evidence | What you can check |
| --- | --- |
| [saved.csv](saved.csv) | Nine saved jobs and ten separate comparison postings, with dates and links |
| [used.md](used.md) | What qualifies as an application and how I checked the nine descriptions |
| [rounds.md](rounds.md) | The three title reviews, every pick and the points earned |
| [checks.md](checks.md) | The ten new examples, a second opinion and a rerun |
| [digest.md](digest.md) | Which jobs deserved application time on Friday, 11 December |
| [prompts.md](prompts.md) | The instructions, inputs and replies behind the exercise |

I used the professor’s example for the structure and evidence log. TJ’s write-up helped me think about a saved item that’s still waiting for a decision. I kept that distinction in the application record. [Professor’s example](https://github.com/Siddhant-Goswami/second-brain-example) · [TJ’s example](https://github.com/Saiteja-hustle/TJ-Second-Brain)

## The Windows app

The app saves the posting, my assessment and the next action in one place. It uses Python, Tkinter and SQLite. Saved records are available offline. Refreshing employer boards needs an internet connection.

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

Use **Back up database** in the main window to save a consistent SQLite copy. To inspect a backup without replacing your current records, make a copy of the backup and open that copy with the database option:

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

The tests use temporary databases and sample postings. They cover repeat imports, a failed refresh, a job leaving and reappearing, and an imported job that already has your notes.

The app’s capture and ranking workflow draws on Varun’s *Second Brain* project. [Original repository](https://github.com/varunb1996/Second-Brain)
