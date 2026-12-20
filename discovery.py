"""Employer-board discovery, local screening and capture history."""
import json
import re
from time import perf_counter_ns
from datetime import date, datetime, timezone
from html import unescape
from html.parser import HTMLParser
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from tracker import JOBS, validate

START_BOARDS = (("Sarvam", "Ashby", "sarvam"), ("Careem", "Greenhouse", "careem"),
                ("Tamara", "Greenhouse", "tamara"))
ENDPOINTS = {"Ashby": "https://api.ashbyhq.com/posting-api/job-board/{}?includeCompensation=true",
             "Greenhouse": "https://boards-api.greenhouse.io/v1/boards/{}/jobs?content=true"}
MARKETS = {"India": r"india|bengaluru|bangalore|hyderabad|mumbai|pune|chennai|gurugram|gurgaon|noida|delhi|kochi|ahmedabad|kolkata",
           "UAE": r"uae|u\.a\.e|united arab emirates|dubai|abu dhabi|sharjah|ajman|ras al khaimah"}
FAMILIES = [
    ("Generative AI Engineer", r"gen[ -]?ai|generative ai|\bllm\b|agentic ai"),
    ("Data Scientist", r"data scien|applied scientist|decision scientist"),
    ("Data Engineer", r"data engineer|data platform|data infrastructure|analytics engineer|data pipeline"),
    ("Data Analyst", r"data analy|business intelligence|analytics analyst|bi analyst"),
    ("AI Engineer", r"\bai\b|\bml\b|machine learning|deep learning|computer vision|\bnlp\b"),
]
SENIOR = re.compile(r"\b(senior|sr\.?|staff|principal|lead|director|head|manager|architect)\b", re.I)
YEAR_RANGE = r"[ \t]*(?:[-–—]|\bto\b)[ \t]*"
JUNIOR = re.compile(
    r"\b(fresher[s]?|new grad(?:uate)?s?|recent graduates?|entry[- ]level|early[- ]career|"
    r"junior|trainee|intern(?:ship)?|graduate trainee|graduate engineer)\b"
    rf"|\b0{YEAR_RANGE}[123][ \t]*(?:years?|yrs?)\b", re.I,
)
# Match the entire range, including zero, so the upper end cannot be
# mistaken for the minimum. Keep the nearby wording for manual review.
YEARS = re.compile(
    r"\b(?:minimum(?: of)? |at least )?(?P<minimum>\d{1,2})"
    rf"(?:{YEAR_RANGE}\d{{1,2}})?[ \t]*\+?[ \t]*(?:years?|yrs?)\b"
    r"(?:[^\n.!?;]{0,65}?\bexperience\b|[ \t]+(?:in|working (?:in|with)|building|developing)"
    r"[ \t]+[^\n.!?;]{1,70})", re.I,
)
SKILL_WORDS = ("Python", "SQL", "Pandas", "NumPy", "PyTorch", "TensorFlow", "LangChain", "RAG", "Spark", "PySpark", "Power BI", "dbt", "Airflow", "Docker", "AWS", "Azure", "GCP", "MLflow", "scikit-learn", "Tableau", "Snowflake", "Kafka")


def utcnow():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def refresh_start():
    # Windows wall time can repeat across workers inside the same clock tick.
    return f"{utcnow()}/{perf_counter_ns():020d}"


def public_url(value):
    parts = urlsplit(value.strip())
    if parts.scheme not in ("https", "http") or not parts.hostname or parts.username or parts.password:
        raise ValueError("Use a full public posting URL starting with https:// or http://.")
    return parts


def identity(url):
    parts = public_url(url)
    params = [(k,v) for k,v in parse_qsl(parts.query, keep_blank_values=True)
              if not k.lower().startswith("utm_") and k.lower() not in ("gh_src","lever-source")]
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/"), urlencode(sorted(params)), ""))


class Plain(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def handle_starttag(self, tag, attrs):
        if tag in ("br","li","p","div","h2","h3"): self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("li","p","div","h2","h3"): self.parts.append("\n")


def plain(html):
    parser = Plain()
    parser.feed(unescape(html or ""))
    return "\n".join(line.strip() for line in "".join(parser.parts).splitlines() if line.strip())


def role_family(title):
    if re.search(r"\b(sales|recruiter|marketing manager|account executive|product manager)\b", title, re.I):
        return ""
    for name, pattern in FAMILIES:
        if re.search(pattern, title, re.I): return name
    return ""


def markets(location):
    return [name for name, pattern in MARKETS.items() if re.search(r"\b(?:"+pattern+r")\b", location, re.I)]


def evidence(title, description):
    if SENIOR.search(title) or re.search(r"\b(?:engineer|sde)\s*(?:3|iii|iv|4)\b",title,re.I):
        return "Senior title", title
    for years in YEARS.finditer(description):
        if int(years["minimum"]) > 0:
            return "Check experience", years.group().strip()
    early = JUNIOR.search(title+"\n"+description)
    if early:
        return "Early-career signal", early.group()
    return "Check experience", "The captured text has no recognized early-career signal."


def mentioned(text):
    return {skill for skill in SKILL_WORDS if re.search(r"(?<!\w)"+re.escape(skill)+r"(?!\w)", text, re.I)}


def eligibility_notes(job):
    text = job["Role"]+"\n"+job["Job description"]
    signals = (("Nationality requirement", r"\b(?:emirati nationals?|uae nationals? only|indian nationals? only)\b"),
               ("Local residence", r"\b(?:must (?:already )?(?:reside|be based|live) in|currently residing in) [^.;\n]{2,50}"),
               ("Sponsorship restriction", r"\b(?:no (?:visa )?sponsorship|cannot (?:provide |offer )?(?:visa )?sponsorship)\b"),
               ("Unpaid role", r"\bunpaid (?:internship|role|position)\b"))
    notes = []
    for name, pattern in signals:
        hit = re.search(pattern,text,re.I)
        if hit: notes.append(f"{name}: {hit.group().strip()}")
    return notes


def priority(job, profile):
    roles = [s.strip().casefold() for s in profile.get("Role preference","").split(">")]
    family = role_family(job["Role"]).casefold()
    level = evidence(job["Role"],job["Job description"])[0]
    overlap = mentioned(job["Job description"]) & mentioned(profile.get("Core skills and evidence",""))
    day = job.get("Date posted")
    ordinal = date.fromisoformat(day).toordinal() if day else 0
    return ({"Early-career signal":0,"Check experience":1,"Senior title":2}[level],
            roles.index(family) if family in roles else len(roles), -len(overlap), -ordinal, job["Role"].casefold())


def iso_day(value):
    try: return date.fromisoformat((value or "")[:10]).isoformat()
    except (ValueError,TypeError): return ""


def fetch_board(board):
    url = ENDPOINTS[board["provider"]].format(board["token"])
    request = Request(url, headers={"User-Agent":"JobSearchSecondBrain/1.0", "Accept":"application/json"})
    with urlopen(request, timeout=18) as response:
        raw = response.read(24_000_001)
    if len(raw) > 24_000_000:
        raise ValueError("Feed exceeds the download limit. Previous results were kept.")
    return parse_board(board, json.loads(raw))


def parse_board(board, payload):
    entries = payload.get("jobs") if isinstance(payload,dict) else None
    if not isinstance(entries,list): raise ValueError("The source returned an unrecognized job feed.")
    matches = []
    for item in entries:
        if not isinstance(item,dict): raise ValueError("The feed contains an unreadable posting.")
        if board["provider"]=="Ashby":
            if item.get("isListed") is False: continue
            title, url = item.get("title"), item.get("jobUrl")
            country = ((item.get("address") or {}).get("postalAddress") or {}).get("addressCountry","")
            locations = [item.get("location",""), {"IN":"India","AE":"UAE"}.get(country,country)]
            for other in item.get("secondaryLocations") or []:
                locations.append(other.get("location",""))
            description = item.get("descriptionPlain") or plain(item.get("descriptionHtml"))
            posted = iso_day(item.get("publishedAt"))
            salary = (item.get("compensation") or {}).get("compensationTierSummary","")
            deadline = ""
        else:
            if "internal_job_id" in item and item["internal_job_id"] is None: continue
            title, url = item.get("title"), item.get("absolute_url")
            locations = [(item.get("location") or {}).get("name","")]
            description = plain(item.get("content"))
            posted = iso_day(item.get("first_published"))
            deadline = iso_day(item.get("application_deadline"))
            salary = ""
        location = " · ".join(dict.fromkeys(str(x) for x in locations if x))
        regions = markets(location)
        if not title or not role_family(title) or not regions: continue
        if not url: raise ValueError("A matching posting is missing its original URL.")
        public_url(url)
        matches.append({"Company":board["company"], "Role":unescape(title), "City":location,
                        "Country":regions[0] if len(regions)==1 else "", "Role family":role_family(title),
                        "Date posted":posted, "Deadline":deadline, "Salary":salary,
                        "URL":url, "Portal/Source":board["provider"]+" / "+board["company"],
                        "Job description":description})
    return len(entries), matches


class Inbox:
    def __init__(self, store):
        self.store = store
        self.db = store.db
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS boards (
          id INTEGER PRIMARY KEY, company TEXT NOT NULL, provider TEXT NOT NULL, token TEXT NOT NULL,
          enabled INTEGER NOT NULL DEFAULT 1, UNIQUE(provider,token));
        CREATE TABLE IF NOT EXISTS leads (
          id INTEGER PRIMARY KEY, board INTEGER, identity TEXT NOT NULL UNIQUE, payload TEXT NOT NULL,
          first_seen TEXT NOT NULL, last_seen TEXT NOT NULL, available INTEGER NOT NULL DEFAULT 1,
          dismissed INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS pulls (
          id INTEGER PRIMARY KEY, board INTEGER NOT NULL, started TEXT NOT NULL, finished TEXT NOT NULL,
          scanned INTEGER, matched INTEGER, added INTEGER, error TEXT);
        """)
        with self.db:
            self.db.executemany("INSERT OR IGNORE INTO boards(company,provider,token) VALUES(?,?,?)",START_BOARDS)

    def add_board(self, company, provider, token):
        token = token.strip().strip("/")
        if not company.strip() or provider not in ENDPOINTS or not re.fullmatch(r"[\w-]{1,100}",token, re.ASCII):
            raise ValueError("Enter the company and the board slug from its Ashby or Greenhouse careers URL.")
        with self.db:
            self.db.execute("INSERT INTO boards(company,provider,token) VALUES(?,?,?)",(company.strip(),provider,token))

    def boards(self):
        return [dict(r) for r in self.db.execute("SELECT * FROM boards ORDER BY company")]

    def toggle(self, board):
        with self.db:
            self.db.execute("UPDATE boards SET enabled=1-enabled WHERE id=?", (board,))

    def finish(self, board, started, scanned=0, matches=(), error=None):
        now = utcnow()
        added = 0
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            newer = self.db.execute("SELECT 1 FROM pulls WHERE board=? AND started>? AND error IS NULL",
                                    (board,started)).fetchone()
            if newer and not error: error = "Superseded by a newer refresh."
            if not error:
                self.db.execute("UPDATE leads SET available=0 WHERE board=?", (board,))
                for data in matches:
                    key = identity(data["URL"])
                    existing = self.db.execute("SELECT id FROM leads WHERE identity=?", (key,)).fetchone()
                    if not existing: added += 1
                    self.db.execute("""INSERT INTO leads(board,identity,payload,first_seen,last_seen) VALUES(?,?,?,?,?)
                        ON CONFLICT(identity) DO UPDATE SET payload=excluded.payload,board=excluded.board,
                        last_seen=excluded.last_seen,available=1""", (board,key,json.dumps(data),now,now))
            self.db.execute("INSERT INTO pulls(board,started,finished,scanned,matched,added,error) VALUES(?,?,?,?,?,?,?)",
                            (board,started,now,None if error else scanned,None if error else len(matches),None if error else added,error))
        return added

    def capture(self, data):
        for key in ("Company","Role","URL","Job description","Portal/Source"):
            if not data.get(key,"").strip(): raise ValueError(f"Enter {key}.")
        key = identity(data["URL"])
        if data.get("Date posted") and not iso_day(data["Date posted"])==data["Date posted"]:
            raise ValueError("Use YYYY-MM-DD for the posting date.")
        now = utcnow()
        with self.db:
            cur = self.db.execute("INSERT OR IGNORE INTO leads(identity,payload,first_seen,last_seen) VALUES(?,?,?,?)",
                                  (key,json.dumps(data),now,now))
            if not cur.rowcount: raise ValueError("This posting is already in your discovery inbox.")

    def leads(self):
        tracked = self.tracked()
        return [{**dict(r),"job":json.loads(r["payload"]),"tracked":r["identity"] in tracked}
                for r in self.db.execute("SELECT * FROM leads")]

    def tracked(self):
        links = self.db.execute("SELECT id,dedupe FROM records WHERE section=? AND dedupe IS NOT NULL",(JOBS,))
        return {identity(row["dedupe"]):row["id"] for row in links}

    def dismiss(self, lead):
        with self.db: self.db.execute("UPDATE leads SET dismissed=1-dismissed WHERE id=?",(lead,))

    def promote(self, lead):
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            row = self.db.execute("SELECT * FROM leads WHERE id=?",(lead,)).fetchone()
            if row is None: raise ValueError("This capture no longer exists.")
            existing = self.tracked().get(row["identity"])
            if existing: return existing
            if not row["available"]: raise ValueError("The posting left the matching feed. Check the employer’s careers page.")
            data = json.loads(row["payload"])
            data.update({"Status":"Found","Screen":"Verify","Next action":"Review requirements, eligibility and fit."})
            data["Screen evidence"] = "\n".join(eligibility_notes(data))
            if row["board"]:
                data["Apply route"]="3"
                data["Competition evidence"]="Employer ATS board. Confirm application steps. Applicant count and visibility unverified."
            return self.store._insert(JOBS,validate(JOBS,data))
