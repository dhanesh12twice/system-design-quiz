"""Checks questions.json before it goes live. Usage: python3 check.py [old.json]"""
import json,sys,os
here=os.path.dirname(os.path.abspath(__file__)); d=json.load(open(os.path.join(here,"questions.json"))); e=[]
if d.get("format")!=1: e.append("format must be 1")
ids=set(); texts=set()
for q in d["questions"]:
    i=q.get("i")
    if not isinstance(i,int) or i in ids: e.append(f"{i}: id missing or repeated")
    ids.add(i)
    if q["q"].lower() in texts: e.append(f"{i}: repeated question")
    texts.add(q["q"].lower())
    if len(q["q"].split())>15: e.append(f"{i}: question over 15 words")
    if q["l"] not in ("E","M","H"): e.append(f"{i}: level")
    if len(q["o"])!=4 or len({o.lower() for o in q["o"]})!=4: e.append(f"{i}: needs 4 different options")
    if any(not o or len(o.split())>3 for o in q["o"]): e.append(f"{i}: option empty or over 3 words")
    if not (isinstance(q["a"],int) and 0<=q["a"]<len(q["o"])): e.append(f"{i}: answer")
    if not q.get("h") or not q.get("t"): e.append(f"{i}: hint or topic missing")
    if q.get("n") not in d["notes"]: e.append(f"{i}: note {q.get('n')} missing")
b=d.get("book")
if b:
    secs=[k for c in b["chapters"] for k in c["s"]]
    if len(secs)!=len(set(secs)) or set(secs)!=set(b["text"]): e.append("book: contents list and texts do not match")
    for k,v in b["text"].items():
        if any(not p.strip() or p.count("**")%2 for p in v["p"]) or not (v["p"] or v.get("e")): e.append(f"book {k}: empty text or open bold mark")
        if any(len(r)!=3 or not all(x.strip() for x in r) for r in v.get("e",[])): e.append(f"book {k}: every row needs term, meaning and example")
        if k not in d["notes"] and not v.get("t"): e.append(f"book {k}: no title")
    print("book:",len(b["chapters"]),"chapters,",len(secs),"sections,",sum(len(v.get("e",[])) for v in b["text"].values()),"terms")
if len(sys.argv)>1:
    old=json.load(open(sys.argv[1]))
    if d["version"]<=old["version"]: e.append("version must go up, or phones will ignore the file")
print("\n".join(e) or f"OK: version {d['version']}, {len(d['questions'])} questions, {len(d['notes'])} notes"); sys.exit(bool(e))
