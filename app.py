"""Native Windows interface. Run with Python 3.9+ and Tk."""
import argparse
import sqlite3
import tkinter as tk
from datetime import date
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from tracker import (ROOT, JOBS, COMPANIES, SKILLS, VAULT, PREP, WEEKS, PROFILE, SECTIONS,
                     FIELDS, DEFAULTS, FIT, COMP, COMPONENTS, SIGNALS, Database, monday, weekly)

NAV = "#1c3834"
BG = "#f5f4ee"
INK = "#172f2b"
MUTED = "#526660"
ACCENT = "#136a56"
WHITE = "#ffffff"
FONT = "Segoe UI"
DISPLAY = {
    JOBS: ["Company", "Role", "Country", FIT, COMP, "Verdict", "Status", "Next action"],
    COMPANIES: ["Company", "Country", "Funding stage", "Next check", "Hiring contact"],
    SKILLS: ["Skill", "Postings requiring skill", "My level", "Status", "Evidence or next exercise"],
    VAULT: ["Asset name", "Type", "Role family", "Version", "Status", "Sent on"],
    PREP: ["Question", "Topic", "Role family", "Confidence", "Review due", "Review state"],
    WEEKS: ["Week starting Monday", "Applications sent", "Responses", "Personalized outreach sent", "Applications remaining", "Outreach remaining"],
}
VIEWS = {
    JOBS: ["All records", "Apply first", "Verify UAE", "Follow up", "Skipped"],
    COMPANIES: ["All records", "First check", "Due for a visit"],
    SKILLS: ["All records", "Learn next", "Assess first"],
    VAULT: ["All records", "Ready resumes", "Ready outreach", "Referral contacts"],
    PREP: ["All records", "Practise today", "Weak by role", "Unscheduled"],
    WEEKS: ["Latest reviews", "Application shortfall", "Outreach shortfall"],
}
NEW = dict(zip(SECTIONS, ["Add job", "Add company", "Add skill", "Add asset", "Add question", "Add week"]))
LONG = {"Job description", "Next action", "Screen evidence", "Competition evidence", "Notes", "Copy or evidence",
        "Question", "My answer", "Weak spots", "Evidence or next exercise", "What’s working", "What to change",
        "Evidence or source", "Core skills and evidence", "Projects and personal contribution",
        "Internships and certifications", "Current city and relocation", "Role preference"}
JOB_GROUPS = {
    "Posting": ["Company", "Role", "Role family", "Country", "City", "Portal/Source", "URL", "Date posted", "Deadline", "Job description"],
    "Requirements": ["Experience required", "Salary", "Skills required", *COMPONENTS],
    "Competition": ["Applicant count (if shown)", "Portal reach", "Applicant signal", "Apply route", "Role visibility", "Competition evidence"],
    "Eligibility": ["Screen", "Screen evidence", "Sponsorship fit", "Outside-UAE fit", "Employer verified"],
    "Progress": ["Status", "Next action", "Next action due", "Applied on", "First response on", "Resume version"],
}
HINT = {
    "Requirements": "Enter mandatory skill tags separated by commas or pipes. Leave unassessed points empty.",
    "Competition": "Use 1 for low, 3 for medium and 5 for high. Record the source label, including bounds.",
    "Eligibility": "Record the evidence for your screen. UAE roles also need sponsorship, location and employer checks.",
    "Progress": "Use YYYY-MM-DD. Record submission and first substantive reply dates for the weekly totals.",
    "Posting": "Company and role are required. Use the employer’s posting URL where available.",
}


def visible(view, row, today):
    due = lambda key: bool(row.get(key)) and row[key] <= today
    if view == "Apply first": return row["Verdict"] == "APPLY NOW"
    if view == "Verify UAE": return row.get("Country") == "UAE" and row["Verdict"] == "APPLY LATER"
    if view == "Follow up": return row.get("Status") in ("Applied", "Followed up") and due("Next action due")
    if view == "Skipped": return row["Verdict"] == "SKIP"
    if view == "First check": return not row.get("Last checked")
    if view == "Due for a visit": return due("Next check")
    if view == "Learn next": return row.get("My level") in ("New", "Guided") and row["Postings requiring skill"] > 0
    if view == "Assess first": return row.get("My level", "") in ("", "Unassessed") and row["Postings requiring skill"] > 0
    if view == "Ready resumes": return row.get("Type") == "Resume" and row.get("Status") == "Ready"
    if view == "Ready outreach": return row.get("Type") in ("Cold email", "LinkedIn DM") and row.get("Status") == "Ready" and not row.get("Sent on")
    if view == "Referral contacts": return row.get("Type") == "Referral contact"
    if view == "Practise today": return row.get("Review state") == "Due"
    if view == "Weak by role": return row.get("Confidence") == "Weak"
    if view == "Unscheduled": return row.get("Review state") == "Schedule"
    if view == "Application shortfall": return row["Applications remaining"] > 0
    if view == "Outreach shortfall": return row["Outreach remaining"] > 0
    return True


def button(parent, label, action, primary=False, **options):
    return tk.Button(parent, text=label, command=action, bg=ACCENT if primary else WHITE,
                     fg=WHITE if primary else INK, activebackground="#cce5dc", activeforeground=INK,
                     font=(FONT, 10, "bold" if primary else "normal"), bd=0,
                     padx=14, pady=7, cursor="hand2", **options)


def label(parent, text, size=10, color=INK, bold=False, bg=BG, **kw):
    return tk.Label(parent, text=text, font=(FONT, size, "bold" if bold else "normal"),
                    fg=color, bg=bg, anchor="w", **kw)


class Editor(tk.Toplevel):
    def __init__(self, app, section, row):
        super().__init__(app)
        self.app, self.section, self.row = app, section, row
        self.inputs = {}
        self.title(section if section == PROFILE else ("Edit record" if row else NEW[section]))
        self.geometry(f"760x{min(740, self.winfo_screenheight()-100)}")
        self.minsize(560, 420)
        self.configure(bg=BG)
        self.transient(app)
        self.grab_set()
        label(self, self.title(), 20, bold=True).pack(fill="x", padx=22, pady=(16, 6))
        foot = tk.Frame(self, bg=BG)
        foot.pack(side="bottom", fill="x", padx=18, pady=12)
        button(foot, "Save changes", self.save, True).pack(side="right")
        button(foot, "Cancel", self.destroy).pack(side="right", padx=7)
        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True, padx=18, pady=(4, 0))
        keys = [k for k,v in FIELDS[section].items() if v["type"] != "calculated"]
        if section == JOBS:
            groups = JOB_GROUPS
        elif section == PROFILE:
            groups = {"Candidate": keys[4:], "Scoring & targets": keys[:4]}
        else:
            groups = {"Details": keys}
        initial = {**DEFAULTS.get(section, {}), **(row or {})}
        if section == WEEKS and not row:
            initial["Week starting Monday"] = monday(date.today()).isoformat()
        for group, fields in groups.items():
            page = tk.Frame(self.tabs, bg=WHITE)
            self.tabs.add(page, text=group)
            canvas = tk.Canvas(page, bg=WHITE, highlightthickness=0)
            bar = ttk.Scrollbar(page, command=canvas.yview)
            bar.pack(side="right", fill="y")
            canvas.pack(side="left", fill="both", expand=True)
            canvas.configure(yscrollcommand=bar.set)
            form = tk.Frame(canvas, bg=WHITE, padx=15, pady=12)
            win = canvas.create_window((0,0), window=form, anchor="nw")
            canvas.bind("<Configure>", lambda e,c=canvas,w=win: c.itemconfigure(w,width=e.width))
            form.bind("<Configure>", lambda e,c=canvas: c.configure(scrollregion=c.bbox("all")))
            form.columnconfigure(1, weight=1)
            hint = HINT.get(group, "Enter dates as YYYY-MM-DD. Blank fields can be filled in later.")
            label(form, hint, color=MUTED, bg=WHITE, wraplength=570).grid(row=0,column=0,columnspan=2,sticky="ew",pady=(0,12))
            for idx,key in enumerate(fields,1):
                field = FIELDS[section][key]
                title = key + ("  (YYYY-MM-DD)" if field["type"] == "date" else "")
                label(form,title,bg=WHITE,wraplength=180).grid(row=idx,column=0,sticky="nw",padx=(0,14),pady=7)
                value = initial.get(key,"")
                if field["type"] == "choice":
                    widget = ttk.Combobox(form, values=["",*field["choices"]], state="readonly")
                    widget.set(value)
                elif key in LONG:
                    widget = tk.Text(form,height=6 if key=="Job description" else 3,wrap="word",font=(FONT,10),
                                     relief="solid",bd=1,highlightthickness=0,undo=True)
                    widget.insert("1.0", value)
                else:
                    widget = ttk.Entry(form)
                    widget.insert(0, value)
                widget.grid(row=idx,column=1,sticky="ew",pady=5,ipady=3)
                self.inputs[key] = widget
        self.bind("<MouseWheel>", self.scroll)
        self.bind("<Control-s>", lambda e: self.save())
        self.bind("<Escape>", lambda e: self.destroy())
        self.after_idle(next(iter(self.inputs.values())).focus_set)

    def scroll(self,event):
        canvas = next(w for w in self.nametowidget(self.tabs.select()).winfo_children() if isinstance(w,tk.Canvas))
        canvas.yview_scroll(-int(event.delta/120),"units")

    def save(self):
        values = {k:(w.get("1.0","end-1c") if isinstance(w,tk.Text) else w.get()) for k,w in self.inputs.items()}
        try:
            record_id = self.app.store.save(self.section, values, (self.row or {}).get("_id"), (self.row or {}).get("_version"))
        except (ValueError, sqlite3.Error) as err:
            messagebox.showerror("Could not save", str(err), parent=self)
            return
        self.destroy()
        self.app.refresh()
        if self.section == self.app.section and self.app.tree.exists(str(record_id)):
            self.app.tree.selection_set(str(record_id))
            self.app.tree.see(str(record_id))


class App(tk.Tk):
    def __init__(self, db_path):
        super().__init__()
        self.store = Database(db_path)
        self.title("Job Search Second Brain")
        self.geometry(f"{min(1360,self.winfo_screenwidth()-60)}x{min(790,self.winfo_screenheight()-90)}")
        self.minsize(850,530)
        self.configure(bg=BG)
        self.protocol("WM_DELETE_WINDOW", self.close)
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Treeview",background=WHITE,fieldbackground=WHITE,foreground=INK,rowheight=34,font=(FONT,10),borderwidth=0)
        style.configure("Treeview.Heading",background="#e6ebe4",foreground=INK,font=(FONT,9,"bold"),padding=7,relief="flat")
        style.map("Treeview",background=[("selected","#cce5dc")],foreground=[("selected",INK)])
        style.configure("TEntry",padding=5)
        style.configure("TCombobox",padding=4)
        sidebar = tk.Frame(self,bg=NAV,width=218)
        sidebar.pack(side="left",fill="y")
        sidebar.pack_propagate(False)
        label(sidebar,"Job Search\nSecond Brain",21,WHITE,True,NAV,justify="left").pack(fill="x",padx=20,pady=(25,24))
        self.nav = {}
        self.discovery = None
        button(sidebar,"Find jobs",self.find_jobs,True).pack(fill="x",padx=6,pady=(0,8))
        for section in SECTIONS:
            item = tk.Button(sidebar,text=section,anchor="w",font=(FONT,10),padx=18,pady=10,fg=WHITE,bg=NAV,
                             bd=0,activebackground="#315950",activeforeground=WHITE,cursor="hand2",command=lambda s=section:self.show(s))
            item.pack(fill="x",padx=6,pady=1)
            self.nav[section] = item
        for title,fn in [("Back up database",self.backup),("Scoring & workflow",self.guide),("Profile & targets",self.profile)]:
            tk.Button(sidebar,text=title,command=fn,anchor="w",bg=NAV,fg="#d9e9e1",font=(FONT,10),
                      relief="flat",cursor="hand2",padx=18,pady=7).pack(side="bottom",fill="x",padx=6)
        self.body = tk.Frame(self,bg=BG,padx=22,pady=18)
        self.body.pack(side="left",fill="both",expand=True)
        self.query = tk.StringVar()
        self.view = tk.StringVar()
        self.section = JOBS
        self.show(JOBS)
        self.query.trace_add("write",lambda *_:self.display())
        self.bind("<Control-n>",lambda e:self.edit(new=True) if self.grab_current() is None else None)
        self.bind("<Control-f>",lambda e:self.search.focus_set() if self.grab_current() is None else None)
        self.after(60000,self.tick)

    def close(self):
        self.store.db.close()
        self.destroy()

    def tick(self):
        self.refresh()
        self.after(60000,self.tick)

    def profile(self):
        Editor(self,PROFILE,self.store.snapshot()[PROFILE][0])

    def find_jobs(self):
        from discover_window import DiscoverWindow
        if self.discovery is None or not self.discovery.winfo_exists():
            self.discovery = DiscoverWindow(self)
        else:
            self.discovery.load()
            self.discovery.deiconify()
        self.discovery.lift()
        self.discovery.focus_set()

    def show(self,section):
        for w in self.body.winfo_children(): w.destroy()
        self.section = section
        self.tree = None
        self.order = None
        self.query.set("")
        self.view.set(VIEWS[section][0])
        for name,btn in self.nav.items():
            btn.configure(bg=ACCENT if name==section else NAV,font=(FONT,10,"bold" if name==section else "normal"))
        top=tk.Frame(self.body,bg=BG)
        top.pack(fill="x")
        label(top,section,23,bold=True).pack(side="left")
        button(top,NEW[section],lambda:self.edit(new=True),True).pack(side="right")
        self.stats=tk.Frame(self.body,bg=BG)
        self.stats.pack(fill="x",pady=(18,15))
        tools=tk.Frame(self.body,bg=BG)
        tools.pack(fill="x",pady=(0,9))
        label(tools,"View",color=MUTED).pack(side="left",padx=(0,6))
        filt=ttk.Combobox(tools,state="readonly",textvariable=self.view,values=VIEWS[section],width=19)
        filt.pack(side="left")
        filt.bind("<<ComboboxSelected>>",lambda e:self.change_view())
        self.search=ttk.Entry(tools,textvariable=self.query,width=25)
        self.search.pack(side="right")
        label(tools,"Search",color=MUTED).pack(side="right",padx=8)
        panel=tk.Frame(self.body,bg=WHITE)
        panel.pack(fill="both",expand=True)
        panel.grid_columnconfigure(0,weight=1)
        panel.grid_rowconfigure(0,weight=1)
        columns=DISPLAY[section]
        self.tree=ttk.Treeview(panel,columns=columns,show="headings",selectmode="browse")
        self.tree.grid(row=0,column=0,sticky="nsew")
        for key in columns:
            text={FIT:"Fit /100",COMP:"Comp. /5"}.get(key,key)
            self.tree.heading(key,text=text,anchor="w",command=lambda k=key:self.sort(k))
            width=320 if key=="Question" else 82 if key in (FIT,COMP,"Country","Version") else max(120,min(215,len(text)*8+30))
            self.tree.column(key,width=width,minwidth=64,anchor="w",stretch=key not in (FIT,COMP))
        for orient,side,row,col in [("vertical","ns",0,1),("horizontal","ew",1,0)]:
            scroll=ttk.Scrollbar(panel,orient=orient,command=self.tree.yview if orient=="vertical" else self.tree.xview)
            scroll.grid(row=row,column=col,sticky=side)
            self.tree.configure(**{("yscrollcommand" if orient=="vertical" else "xscrollcommand"):scroll.set})
        self.tree.bind("<Double-1>",lambda e:self.edit() if self.tree.identify_region(e.x,e.y)=="cell" else None)
        self.tree.bind("<Return>",lambda e:self.edit())
        self.tree.bind("<<TreeviewSelect>>",lambda e:self.selection_state())
        self.empty=label(panel,"",12,MUTED,bg=WHITE,justify="center")
        foot=tk.Frame(self.body,bg=BG)
        foot.pack(fill="x",pady=(10,0))
        self.count=label(foot,"",color=MUTED)
        self.count.pack(side="left")
        self.actions=[]
        for name,fn in [("Edit",self.edit),("Delete",self.delete)]+([("Copy for AI review",self.copy_job)] if section==JOBS else []):
            btn=button(foot,name,fn)
            btn.pack(side="right",padx=3)
            self.actions.append(btn)
        self.refresh()

    def change_view(self):
        self.order=None
        self.display()

    def refresh(self):
        self.rows=self.store.snapshot()
        self.by_id={str(r["_id"]):r for r in self.rows[self.section]}
        week=weekly(self.rows,monday(date.today()))
        profile=self.rows[PROFILE][0]
        metrics=[("Apply first",sum(j["Verdict"]=="APPLY NOW" for j in self.rows[JOBS])),
                 ("Applications this week",f"{week['Applications sent']} / {profile['Weekly application target']}"),
                 ("Outreach this week",f"{week['Personalized outreach sent']} / {profile['Weekly outreach target']}")]
        for w in self.stats.winfo_children():w.destroy()
        for index,(caption,value) in enumerate(metrics):
            box=tk.Frame(self.stats,bg="#e7ede4" if index==0 else WHITE,padx=14,pady=8)
            box.grid(row=0,column=index,sticky="nsew",padx=(0,8 if index<2 else 0))
            self.stats.columnconfigure(index,weight=1,uniform="cards")
            label(box,str(value),19,ACCENT,True,box["bg"]).pack(fill="x")
            label(box,caption,9,MUTED,bg=box["bg"]).pack(fill="x")
        self.display()

    def sort(self,key):
        self.order=(key,not self.order[1] if self.order and self.order[0]==key else False)
        self.display()

    def display(self):
        if self.tree is None:return
        selected=self.tree.selection()
        self.tree.delete(*self.tree.get_children())
        view=self.view.get()
        words=self.query.get().casefold().split()
        found=[]
        for row in self.by_id.values():
            hay=" ".join(str(v) for k,v in row.items() if not k.startswith("_")).casefold()
            if visible(view,row,date.today().isoformat()) and all(w in hay for w in words):found.append(row)
        if self.order:
            key,reverse=self.order
            populated=[r for r in found if r.get(key,"")!=""]
            populated.sort(key=lambda r:r[key] if isinstance(r[key],int) else str(r[key]).casefold(),reverse=reverse)
            found=populated+[r for r in found if r.get(key,"")==""]
        elif view=="Apply first":
            found.sort(key=lambda r:(-r[FIT],r[COMP],-date.fromisoformat(r["Date posted"]).toordinal()))
        elif view in ("Verify UAE","Follow up","Due for a visit","Practise today"):
            key={"Due for a visit":"Next check","Practise today":"Review due"}.get(view,"Next action due")
            found.sort(key=lambda r:r.get(key) or "9999")
        elif self.section==WEEKS:found.sort(key=lambda r:r["Week starting Monday"],reverse=True)
        elif self.section==SKILLS:found.sort(key=lambda r:-r["Postings requiring skill"])
        for r in found:
            self.tree.insert("","end",iid=str(r["_id"]),values=[str(r.get(k,"")).replace("\n"," ") or "—" for k in DISPLAY[self.section]])
        if selected and self.tree.exists(selected[0]):self.tree.selection_set(selected[0])
        self.count.configure(text=f"{len(found)} of {len(self.by_id)} records")
        if found:self.empty.place_forget()
        else:
            text="No matching records" if self.by_id else {"Job Pipeline":"Add your first job","Company Radar":"Add a company to watch","Skills Gap Tracker":"Add a skill to track","Weekly Review Log":"Add your first review week"}.get(self.section,"Add your first record")
            self.empty.configure(text=text)
            self.empty.place(relx=.5,rely=.48,anchor="center")
        self.selection_state()

    def selection_state(self):
        for btn in self.actions:btn.configure(state="normal" if self.tree.selection() else "disabled")

    def selected(self):
        ids=self.tree.selection()
        return self.by_id.get(ids[0]) if ids else None

    def edit(self,new=False):
        row=None if new else self.selected()
        if new or row:Editor(self,self.section,row)

    def delete(self):
        row=self.selected()
        if row and messagebox.askyesno("Delete record",f"Delete “{row[next(iter(FIELDS[self.section]))]}”?",parent=self):
            try:self.store.delete(self.section,row)
            except (ValueError,sqlite3.Error) as err:messagebox.showerror("Could not delete",str(err),parent=self)
            self.refresh()

    def copy_job(self):
        row=self.selected()
        if not row:return
        output=["Assess this job from the evidence below. Mark unknowns explicitly. Use these seven sections:",
                "1. Extracted fields (ready to paste into the Job Pipeline)", "2. Fit score + reasoning",
                "3. Competition estimate","4. Skills I'm missing + quick fixes",
                "5. Tailored resume bullet suggestions (using only my real experience, never invent)",
                "6. 120-word cold email / LinkedIn message to the recruiter","7. Verdict: APPLY NOW / APPLY LATER / SKIP",
                "\nSaved posting"]
        output.extend(f"{k}: {row[k]}" for k in FIELDS[JOBS] if row.get(k,"")!="")
        output.append("\nCandidate profile and targets")
        profile=self.rows[PROFILE][0]
        output.extend(f"{k}: {profile[k]}" for k in FIELDS[PROFILE] if profile.get(k,"")!="")
        self.clipboard_clear()
        self.clipboard_append("\n".join(output))
        self.count.configure(text="Job and profile copied")

    def backup(self):
        name=filedialog.asksaveasfilename(title="Save database backup",defaultextension=".sqlite3",
                                         initialfile=f"Job search {date.today()}.sqlite3",filetypes=[("SQLite database","*.sqlite3")])
        if name:
            import tempfile
            try:
                target=Path(name)
                active=Path(self.store.db.execute("PRAGMA database_list").fetchone()[2])
                if target.resolve()==active.resolve():raise ValueError("Choose a file other than the running database.")
                with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
                    stage=Path(tmp)/"backup.sqlite3"
                    dest=sqlite3.connect(stage)
                    try:self.store.db.backup(dest)
                    finally:dest.close()
                    stage.replace(target)
                messagebox.showinfo("Backup saved",name,parent=self)
            except (ValueError,OSError,sqlite3.Error) as err:messagebox.showerror("Backup failed",str(err),parent=self)

    def guide(self):
        win=tk.Toplevel(self)
        win.title("Scoring & workflow")
        win.geometry("820x620")
        text=tk.Text(win,wrap="word",font=(FONT,11),padx=18,pady=15,bg=WHITE,fg=INK)
        bar=ttk.Scrollbar(win,command=text.yview)
        bar.pack(side="right",fill="y")
        text.configure(yscrollcommand=bar.set)
        text.pack(fill="both",expand=True)
        text.insert("1.0",(ROOT/"Quick guide.txt").read_text(encoding="utf-8"))
        text.configure(state="disabled")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Open Job Search Second Brain")
    parser.add_argument("--database",type=Path,default=ROOT/"data"/"job-search.sqlite3")
    parser.add_argument("--discover",action="store_true",help="Open the job discovery inbox at startup")
    args=parser.parse_args()
    app=App(args.database)
    if args.discover:
        app.after_idle(app.find_jobs)
    app.mainloop()

