"""Storage and workbook rules for the offline Job Search Second Brain."""
import json
import re
import sqlite3
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
STARTER = json.loads((ROOT / "starter.json").read_text(encoding="utf-8"))
PROFILE = "Profile & targets"
SECTIONS = tuple(name for name in STARTER if name != "profile")
JOBS, COMPANIES, SKILLS, VAULT, PREP, WEEKS = SECTIONS
FIT = "Fit score (0–100)"
COMP = "Competition score (1–5)"
COMPONENTS = ("Skills match /40", "Fresher access /25", "Learning value /15", "Salary/location /20")
SIGNALS = ("Portal reach", "Applicant signal", "Posting age signal", "Apply route", "Role visibility")
SETTINGS = dict(STARTER["profile"])
PROFILE_LIMITS = {"High fit minimum": (0, 100), "Low competition maximum": (1, 5),
                  "Weekly application target": (0, 999), "Weekly outreach target": (0, 999)}
FIELDS = {s: STARTER[s]["fields"] for s in SECTIONS}
FIELDS[JOBS]["Job description"] = {"type": "text"}
FIELDS[PROFILE] = {k: {"type": "integer", "min": v[0], "max": v[1]} if (v := PROFILE_LIMITS.get(k))
                   else {"type": "text"} for k in SETTINGS}
KEYS = {JOBS: "URL", COMPANIES: "Company", SKILLS: "Skill", WEEKS: "Week starting Monday"}
DEFAULTS = {JOBS: {"Status": "Found", "Screen": "Verify"}, COMPANIES: {"Check every (days)": "7"},
            SKILLS: {"My level": "Unassessed", "Status": "Backlog"}, VAULT: {"Status": "Draft"},
            PREP: {"Confidence": "New"}}


def monday(day):
    return day - timedelta(days=day.weekday())


def tokens(value):
    return {term.strip().casefold() for term in re.split(r"[|,\n]", value) if term.strip()}


def validate(section, values):
    data = {}
    for key, field in FIELDS[section].items():
        if field["type"] == "calculated":
            continue
        value = str(values.get(key, "")).strip()
        data[key] = value
        if not value:
            continue
        if field["type"] == "date":
            try:
                parsed = date.fromisoformat(value)
                if parsed.isoformat() != value:
                    raise ValueError
            except ValueError:
                raise ValueError(f"{key} needs a date in YYYY-MM-DD format.") from None
        elif field["type"] == "integer":
            if not value.isascii() or not value.isdigit() or not field["min"] <= int(value) <= field["max"]:
                raise ValueError(f"{key} must be a whole number from {field['min']} to {field['max']}.")
        elif field["type"] == "choice" and value not in field["choices"]:
            raise ValueError(f"Choose an available value for {key}.")
    required = list(PROFILE_LIMITS) if section == PROFILE else [next(iter(FIELDS[section]))]
    if section == JOBS:
        required += ["Role", "Status"]
        if data["URL"]:
            url = urlsplit(data["URL"])
            if url.scheme not in ("http", "https") or not url.hostname:
                raise ValueError("Enter the full http or https posting URL.")
    for key in required:
        if not data[key]:
            raise ValueError(f"Enter a value for {key}.")
    if section == WEEKS and date.fromisoformat(data["Week starting Monday"]).weekday() != 0:
        raise ValueError("Use the Monday that starts the review week.")
    return data


class Database:
    def __init__(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path, timeout=8)
        self.db.row_factory = sqlite3.Row
        with self.db:
            self.db.execute("CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, "
                            "section TEXT NOT NULL, payload TEXT NOT NULL, version INTEGER NOT NULL DEFAULT 1, "
                            "dedupe TEXT, UNIQUE(section, dedupe))")
            self.db.execute("CREATE UNIQUE INDEX IF NOT EXISTS single_profile ON records(section) "
                            "WHERE section='Profile & targets'")
            self.db.execute("BEGIN IMMEDIATE")
            if not self.db.execute("SELECT 1 FROM records WHERE section=?", (PROFILE,)).fetchone():
                self._insert(PROFILE, SETTINGS)
                for section in SECTIONS:
                    for data in STARTER[section]["records"]:
                        self._insert(section, data)

    def _identity(self, section, data):
        key = data.get(KEYS.get(section, ""), "").strip()
        if section == JOBS and key:
            url = urlsplit(key)
            return url._replace(scheme=url.scheme.lower(), netloc=url.netloc.lower(), fragment="").geturl()
        return key.casefold() or None

    def _insert(self, section, data):
        cur = self.db.execute("INSERT INTO records(section,payload,dedupe) VALUES(?,?,?)",
                              (section, json.dumps(data), self._identity(section, data)))
        return cur.lastrowid

    def save(self, section, values, record_id=None, version=None):
        data = validate(section, values)
        try:
            with self.db:
                if record_id is None:
                    return self._insert(section, data)
                cursor = self.db.execute("UPDATE records SET payload=?,dedupe=?,version=version+1 "
                                         "WHERE id=? AND section=? AND version=?",
                                         (json.dumps(data), self._identity(section, data), record_id, section, version))
                if not cursor.rowcount:
                    raise ValueError("This record changed in another window. Reopen it before saving.")
                return record_id
        except sqlite3.IntegrityError:
            raise ValueError(f"A record with the same {KEYS.get(section, 'identity')} already exists.") from None

    def delete(self, section, row):
        if section == PROFILE:
            raise ValueError("The profile is part of the workspace.")
        with self.db:
            changed = self.db.execute("DELETE FROM records WHERE id=? AND section=? AND version=?",
                                      (row["_id"], section, row["_version"])).rowcount
            if not changed:
                raise ValueError("This record changed in another window. Refresh the list.")

    def snapshot(self, today=None):
        today = today or date.today()
        rows = {s: [] for s in (*SECTIONS, PROFILE)}
        for item in self.db.execute("SELECT * FROM records ORDER BY id"):
            rows[item["section"]].append({**json.loads(item["payload"]), "_id": item["id"], "_version": item["version"]})
        profile = rows[PROFILE][0]
        for job in rows[JOBS]:
            score(job, profile, today)
        frequency = Counter()
        for job in rows[JOBS]:
            if job.get("URL"):
                frequency.update(tokens(job.get("Skills required", "")))
        for row in rows[SKILLS]:
            row["Postings requiring skill"] = frequency[row["Skill"].strip().casefold()]
        for row in rows[COMPANIES]:
            if row.get("Last checked") and row.get("Check every (days)"):
                row["Next check"] = (date.fromisoformat(row["Last checked"]) + timedelta(days=int(row["Check every (days)"]))).isoformat()
        for row in rows[PREP]:
            due = row.get("Review due")
            row["Review state"] = "Schedule" if not due else "Due" if due <= today.isoformat() else "Upcoming"
        for row in rows[WEEKS]:
            row.update(weekly(rows, date.fromisoformat(row["Week starting Monday"])))
        return rows


def score(job, profile, today):
    posted = job.get("Date posted")
    age = (today - date.fromisoformat(posted)).days if posted else -1
    job["Posting age signal"] = "" if age < 0 else 1 if age <= 1 else 3 if age <= 6 else 5
    points = [int(job[k]) for k in COMPONENTS if job.get(k, "") != ""]
    signals = [int(job[k]) for k in SIGNALS if job.get(k, "") != ""]
    job[FIT] = sum(points) if len(points) == 4 else ""
    count_signal = int(job.get("Applicant signal") or 0)
    job[COMP] = max(count_signal if count_signal >= 4 else 1, int(sum(signals) / len(signals) + .5)) if len(signals) >= 3 else ""
    uae = job.get("Country") == "UAE"
    eligibility = [job.get(k) for k in ("Sponsorship fit", "Outside-UAE fit")]
    employer = job.get("Employer verified")
    deadline = job.get("Deadline")
    if job.get("Applied on") or job.get("Status") not in ("Found", "Shortlisted"):
        result = ""
    elif (job.get("Screen") == "Reject" or (deadline and deadline < today.isoformat())
          or (uae and ("Fails" in eligibility or employer == "No"))):
        result = "SKIP"
    elif (job.get("Screen") == "Clear" and job.get("URL") and job.get("Country") in ("India", "UAE")
          and (not uae or (employer == "Yes" and all(v in ("Meets", "Not applicable") for v in eligibility)))
          and len(points) == 4 and len(signals) >= 4 and 0 <= age <= 6
          and job[FIT] >= int(profile["High fit minimum"]) and job[COMP] <= int(profile["Low competition maximum"])):
        result = "APPLY NOW"
    else:
        result = "APPLY LATER"
    job["Verdict"] = result


def weekly(rows, start):
    low, high = start.isoformat(), (start + timedelta(days=7)).isoformat()
    jobs = [j for j in rows[JOBS] if j.get("URL")]
    applications = sum(low <= j.get("Applied on", "") < high for j in jobs)
    responses = sum(low <= j.get("First response on", "") < high for j in jobs)
    outreach = sum(low <= m.get("Sent on", "") < high for m in rows[VAULT] if m.get("Type") in ("Cold email", "LinkedIn DM"))
    profile = rows[PROFILE][0]
    return {"Applications sent": applications, "Responses": responses, "Personalized outreach sent": outreach,
            "Applications remaining": max(0, int(profile["Weekly application target"]) - applications),
            "Outreach remaining": max(0, int(profile["Weekly outreach target"]) - outreach)}

