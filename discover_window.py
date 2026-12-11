"""Job discovery workspace for the native desktop application."""
import queue
import sqlite3
import threading
import tkinter as tk
import webbrowser
from datetime import date, datetime
from pathlib import Path
from tkinter import ttk, messagebox, filedialog
from tkinter.scrolledtext import ScrolledText

from discovery import ENDPOINTS, Inbox, eligibility_notes, evidence, fetch_board, markets, mentioned, priority, public_url, refresh_start, role_family
from tracker import JOBS, PROFILE

VIEWS = ("To review", "Early-career signals", "Senior titles", "In pipeline", "Dismissed", "Left feed", "All captures")
PORTALS = {"Instahyre":"https://www.instahyre.com/", "Cutshort":"https://cutshort.io/jobs",
           "Wellfound":"https://wellfound.com/jobs", "GulfTalent":"https://www.gulftalent.com/jobs"}


def local_time(value):
    return datetime.fromisoformat(value).astimezone().strftime("%d %b %Y, %H:%M")


def filter_box(parent, variable, values, action, width):
    box = ttk.Combobox(parent,state="readonly",textvariable=variable,values=values,width=width)
    box.pack(side="left",padx=(0,8))
    box.bind("<<ComboboxSelected>>", lambda _: action())
    return box


def action(parent, text, command):
    b = ttk.Button(parent,text=text,command=command)
    b.pack(side="left",padx=(0,6))
    return b


def table(parent, columns, height):
    frame = ttk.Frame(parent)
    frame.pack(fill="both",expand=True)
    tree = ttk.Treeview(frame,columns=list(columns),show="headings",height=height,selectmode="browse")
    for name,width in columns.items():
        tree.heading(name,text=name,anchor="w")
        tree.column(name,width=width,minwidth=55,stretch=True)
    y = ttk.Scrollbar(frame,orient="vertical",command=tree.yview)
    x = ttk.Scrollbar(frame,orient="horizontal",command=tree.xview)
    tree.configure(yscrollcommand=y.set,xscrollcommand=x.set)
    frame.rowconfigure(0,weight=1)
    frame.columnconfigure(0,weight=1)
    tree.grid(row=0,column=0,sticky="nsew")
    y.grid(row=0,column=1,sticky="ns")
    x.grid(row=1,column=0,sticky="ew")
    return tree


class DiscoverWindow(tk.Toplevel):
    def __init__(self,app):
        super().__init__(app)
        self.app = app
        self.inbox = Inbox(app.store)
        self.geometry(f"{min(1180,self.winfo_screenwidth()-70)}x{min(810,self.winfo_screenheight()-90)}")
        self.minsize(790,550)
        self.title("Find jobs · Job Search Second Brain")
        self.events = queue.Queue()
        self.busy = False
        self.protocol("WM_DELETE_WINDOW",self.withdraw)
        body = ttk.Frame(self,padding=15)
        body.pack(fill="both",expand=True)
        header = ttk.Frame(body)
        header.pack(fill="x",pady=(0,10))
        ttk.Label(header,text="Find jobs",font=("Segoe UI",22,"bold")).pack(side="left")
        self.scan_button = ttk.Button(header,text="Refresh employer feeds",command=self.scan)
        self.scan_button.pack(side="right")
        ttk.Button(header,text="Paste a posting",command=self.capture).pack(side="right",padx=8)
        self.tabs = ttk.Notebook(body)
        self.tabs.pack(fill="both",expand=True)
        inbox, sources, history = [ttk.Frame(self.tabs,padding=10) for _ in range(3)]
        for frame,name in ((inbox,"Ranked inbox"),(sources,"Sources"),(history,"Refresh history")): self.tabs.add(frame,text=name)
        self.status = tk.StringVar()
        ttk.Label(body,textvariable=self.status,wraplength=820).pack(fill="x",pady=(7,0))
        filters = ttk.Frame(inbox)
        filters.pack(fill="x",pady=(0,8))
        self.view = tk.StringVar(value=VIEWS[0])
        self.country = tk.StringVar(value="India & UAE")
        self.search = tk.StringVar()
        filter_box(filters,self.view,VIEWS,self.render,20)
        filter_box(filters,self.country,("India & UAE","India","UAE"),self.render,13)
        ttk.Entry(filters,textvariable=self.search,width=24).pack(side="right")
        ttk.Label(filters,text="Search").pack(side="right",padx=5)
        footer = ttk.Frame(inbox)
        footer.pack(side="bottom",fill="x",pady=(8,0))
        self.promote_button = action(footer,"Review in pipeline",self.promote)
        self.open_button = action(footer,"Open original",self.open_original)
        self.dismiss_button = action(footer,"Dismiss",self.dismiss)
        action(footer,"Export this view",self.export)
        self.counter = ttk.Label(footer)
        self.counter.pack(side="right")
        pane = ttk.Panedwindow(inbox,orient="vertical")
        pane.pack(fill="both",expand=True)
        grid,detail = ttk.Frame(pane),ttk.Frame(pane)
        pane.add(grid,weight=3)
        pane.add(detail,weight=2)
        self.jobs = table(grid,{"Role":280,"Company":108,"Market":84,"Experience":143,"Published":97},7)
        self.detail = ScrolledText(detail,height=7,wrap="word",font=("Segoe UI",10),padx=10,pady=8)
        self.detail.pack(fill="both",expand=True)
        self.jobs.bind("<<TreeviewSelect>>",lambda _:self.describe())
        self.jobs.bind("<Double-1>",lambda e:self.promote() if self.jobs.identify_region(e.x,e.y)=="cell" else None)
        self.search.trace_add("write",lambda *_:self.render())
        source_bar = ttk.Frame(sources)
        source_bar.pack(fill="x",pady=(0,8))
        action(source_bar,"Add employer board",self.add_board)
        action(source_bar,"Enable / pause selected",self.toggle)
        portals = ttk.Frame(sources)
        portals.pack(side="bottom",fill="x",pady=(10,0))
        ttk.Label(portals,text="Browse and paste").pack(side="left",padx=(0,10))
        for name,url in PORTALS.items(): action(portals,name,lambda u=url:webbrowser.open(u))
        self.sources = table(sources,{"Company":150,"Feed":100,"Board slug":100,"Enabled":65,"Last attempt":150},7)
        self.history = table(history,{"Company":100,"Finished":143,"Scanned":70,"Matched":70,"New":50,"Result":260},9)
        self.load()
        self.status.set("Refresh the feeds or paste a posting to collect leads." if not self.items else "Showing saved captures.")
        self.bind("<Escape>",lambda _:self.withdraw())

    def load(self):
        self.profile = self.app.store.snapshot()[PROFILE][0]
        self.items = {str(r["id"]):r for r in self.inbox.leads()}
        runs = self.inbox.db.execute("SELECT p.*,b.company FROM pulls p JOIN boards b ON b.id=p.board ORDER BY p.id DESC LIMIT 300").fetchall()
        self.history.delete(*self.history.get_children())
        for r in runs:
            self.history.insert("","end",values=(r["company"],local_time(r["finished"]),*[r[k] if r[k] is not None else "—" for k in ("scanned","matched","added")],r["error"] or "Complete"))
        self.sources.delete(*self.sources.get_children())
        for b in self.inbox.boards():
            last = next((local_time(r["finished"]) for r in runs if r["board"]==b["id"]),"Never")
            self.sources.insert("","end",iid=str(b["id"]),values=(b["company"],b["provider"],b["token"],"Yes" if b["enabled"] else "Paused",last))
        self.render()

    def render(self):
        selected = self.jobs.selection()
        self.jobs.delete(*self.jobs.get_children())
        view, market = self.view.get(),self.country.get()
        terms = self.search.get().casefold().split()
        for key,item in sorted(self.items.items(),key=lambda pair:priority(pair[1]["job"],self.profile)):
            j = item["job"]
            level = evidence(j["Role"],j.get("Job description",""))[0]
            pending = item["available"] and not item["dismissed"] and not item["tracked"]
            visible = {"To review":pending and level!="Senior title", "Early-career signals":pending and level=="Early-career signal",
                       "Senior titles":pending and level=="Senior title","In pipeline":item["tracked"],
                       "Dismissed":item["dismissed"],"Left feed":not item["available"],"All captures":True}
            if not visible[view]: continue
            if market!="India & UAE" and market not in ([j.get("Country")] + markets(j.get("City",""))): continue
            if terms and not all(t in " ".join(str(v) for v in j.values()).casefold() for t in terms): continue
            self.jobs.insert("","end",iid=key,values=(j["Role"],j["Company"],j.get("Country") or "Check location",level,j.get("Date posted") or "Unknown"))
        ids = self.jobs.get_children()
        if ids: self.jobs.selection_set(selected[0] if selected and selected[0] in ids else ids[0])
        self.counter.configure(text=f"{len(ids)} shown")
        self.describe()

    def current(self):
        selection = self.jobs.selection()
        return self.items.get(selection[0]) if selection else None

    def describe(self):
        item = self.current()
        self.open_button.configure(state="normal" if item else "disabled")
        self.promote_button.configure(state="normal" if item and (item["available"] or item["tracked"]) else "disabled")
        self.dismiss_button.configure(state="normal" if item else "disabled",text="Restore" if item and item["dismissed"] else "Dismiss")
        if item:
            j = item["job"]
            level,quote = evidence(j["Role"],j["Job description"])
            common = mentioned(j["Job description"]) & mentioned(self.profile.get("Core skills and evidence",""))
            lines = [j["Role"]+"  ·  "+j["Company"], j.get("City") or j.get("Country") or "Location unconfirmed",
                     f"{level}: {quote}", "Role family: "+(role_family(j["Role"]) or "Unclassified"),
                     "Skill terms shared with your profile: "+(", ".join(sorted(common)) or "None identified"),
                     "Source: "+j["Portal/Source"],"Original: "+j["URL"],
                     f"First captured {local_time(item['first_seen'])}   |   Last seen {local_time(item['last_seen'])}"]
            if not item["available"]: lines.append("This posting was absent from the last successful matching feed.")
            lines.extend(eligibility_notes(j))
            lines.extend(["",j["Job description"]])
            text="\n".join(lines)
        else:
            text="No postings in this view. Refresh employer feeds, paste a posting or change the filters."
        self.detail.configure(state="normal")
        self.detail.delete("1.0","end")
        self.detail.insert("1.0",text)
        self.detail.configure(state="disabled")

    def promote(self):
        item = self.current()
        if not item: return
        try: record_id = self.inbox.promote(item["id"])
        except (sqlite3.Error,ValueError) as err:
            messagebox.showerror("Could not add posting",str(err),parent=self)
            return
        self.load()
        self.withdraw()
        self.app.show(JOBS)
        self.app.tree.selection_set(str(record_id))
        self.app.tree.see(str(record_id))
        self.app.edit()

    def dismiss(self):
        if item:=self.current():
            self.inbox.dismiss(item["id"])
            self.load()

    def open_original(self):
        if item:=self.current(): webbrowser.open(public_url(item["job"]["URL"]).geturl())

    def export(self):
        ids = self.jobs.get_children()
        if not ids:
            self.status.set("This view has no postings to export.")
            return
        path = filedialog.asksaveasfilename(parent=self,title="Export ranked job list",defaultextension=".md",
            initialfile=f"Job shortlist {date.today()}.md",filetypes=[("Markdown","*.md")])
        if not path: return
        lines = ["# Job shortlist", "", f"{date.today()} · {self.view.get()} · {self.country.get()}", ""]
        for i,key in enumerate(ids,1):
            item = self.items[key]
            job = item["job"]
            level,quote = evidence(job["Role"],job["Job description"])
            lines += [f"## {i}. {job['Role']} — {job['Company']}", "", job["URL"], "",
                      f"- Location: {job.get('City') or job.get('Country') or 'Unknown'}",
                      f"- Published: {job.get('Date posted') or 'Unknown'}",
                      f"- Source: {job['Portal/Source']} (last seen {local_time(item['last_seen'])})",
                      f"- Experience: {level} · {quote}"]
            lines.extend("- "+note for note in eligibility_notes(job))
            if not item["available"]: lines.append("- Absent from the latest matching feed.")
            lines.append("")
        try: Path(path).write_text("\n".join(lines), encoding="utf-8")
        except OSError as err: messagebox.showerror("Could not export",str(err),parent=self)
        else: self.status.set(f"Exported {len(ids)} postings to {Path(path).name}.")

    def toggle(self):
        selected = self.sources.selection()
        if selected:
            self.inbox.toggle(int(selected[0]))
            self.load()

    def form(self,title,fields,callback):
        win = tk.Toplevel(self)
        win.title(title)
        win.transient(self)
        win.grab_set()
        frame = ttk.Frame(win,padding=16)
        frame.pack(fill="both",expand=True)
        frame.columnconfigure(1,weight=1)
        widgets={}
        for idx,(name,options) in enumerate(fields):
            ttk.Label(frame,text=name).grid(row=idx,column=0,sticky="nw",padx=(0,12),pady=5)
            if options:
                w=ttk.Combobox(frame,values=options,state="readonly")
                w.set(options[0])
            elif name=="Job description":
                w=ScrolledText(frame,height=9,width=54,wrap="word")
            else: w=ttk.Entry(frame,width=55)
            w.grid(row=idx,column=1,sticky="nsew",pady=3)
            widgets[name]=w
        def save():
            values={k:(w.get("1.0","end-1c") if isinstance(w,tk.Text) else w.get()).strip() for k,w in widgets.items()}
            try: callback(values)
            except (ValueError,sqlite3.Error) as err:
                messagebox.showerror(title,str(err),parent=win)
                return
            win.destroy()
            self.load()
        ttk.Button(frame,text="Save",command=save).grid(row=len(fields),column=1,sticky="e",pady=(8,0))
        next(iter(widgets.values())).focus_set()

    def add_board(self):
        self.form("Add employer board",[("Company",None),("Provider",list(ENDPOINTS)),("Board slug",None)],
                  lambda v:self.inbox.add_board(v["Company"],v["Provider"],v["Board slug"]))

    def capture(self):
        def save(v):
            v["Role family"]=role_family(v["Role"])
            self.inbox.capture(v)
            self.view.set("All captures")
            self.country.set("India & UAE")
            self.search.set("")
            self.tabs.select(0)
            self.status.set("Posting captured.")
        self.form("Paste a posting",[("Company",None),("Role",None),("Country",["","India","UAE"]),("City",None),
                  ("Portal/Source",None),("URL",None),("Date posted",None),("Job description",None)],save)

    def scan(self):
        if self.busy:return
        boards = [b for b in self.inbox.boards() if b["enabled"]]
        if not boards:
            self.status.set("Enable a board in Sources, then refresh.")
            return
        self.busy=True
        self.scan_button.configure(state="disabled")
        self.status.set("Checking employer feeds…")
        def worker():
            for board in boards:
                started=refresh_start()
                try:
                    scanned,matches=fetch_board(board)
                    self.events.put((board["id"],started,scanned,matches,None))
                except Exception as err:
                    self.events.put((board["id"],started,0,[],str(err)))
            self.events.put(None)
        threading.Thread(target=worker,daemon=True).start()
        self.total_new=self.failures=0
        self.after(100,self.poll)

    def poll(self):
        while True:
            try: result=self.events.get_nowait()
            except queue.Empty:break
            if result is None:
                self.busy=False
                self.scan_button.configure(state="normal")
                self.load()
                self.status.set(f"Refresh complete. {self.total_new} new captures. {self.failures} failed feeds. See Refresh history for details.")
                return
            board,started,count,matches,error=result
            try: self.total_new+=self.inbox.finish(board,started,count,matches,error)
            except (ValueError,sqlite3.Error) as err:
                error=str(err)
                self.inbox.finish(board,started,error=error)
            self.failures+=int(bool(error))
        self.after(120,self.poll)

