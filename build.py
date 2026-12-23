"""Render the catalog with Python 3.9+ and the standard library."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent
fields = set("area title authors paper claim ai source status scope code".split())

def render(db):
    stamp = date.fromisoformat(db["updated"])
    records = db["papers"]
    seen, groups = set(), {}
    if not records:
        raise ValueError("Empty catalog")
    for n, r in enumerate(records, 1):
        if set(r) != fields or any(not isinstance(v, str) or (k != "code" and not v.strip()) or "\n" in v for k,v in r.items()):
            raise ValueError(f"Invalid fields in record {n}")
        for key in ("paper","source","code"):
            url = r[key]
            if key == "code" and not url:
                continue
            u = urlsplit(url)
            if u.scheme != "https" or not u.hostname or re.search(r"[\s<>]",url):
                raise ValueError(f"Invalid {key} in record {n}")
        if r["paper"] in seen:
            raise ValueError(f"Duplicate paper {n}")
        seen.add(r["paper"])
        if r["status"] not in ("Paper","Lean","In progress") or not re.fullmatch("[A-Za-z ]+",r["area"]):
            raise ValueError(f"Check status or area in record {n}")
        groups.setdefault(r["area"],[]).append(r)
    nav = " · ".join(f"[{a}](#{a.lower().replace(' ','-')})" for a in groups)
    lean = sum(r["status"]=="Lean" for r in records)
    lines = ["# Awesome AI for Math", "",
        "A curated list of new mathematical results developed with AI. Each entry tracks **what the authors claim**, **how AI contributed** and **which part has a formal proof**.", "",
        f"**{len(records)} entries** · **{len(groups)} areas** · **{lean} report Lean proofs** · Updated {stamp}", "",
        nav, "", "[Suggest a paper](CONTRIBUTING.md) · [Download the data](papers.json) · [Research leads](WATCHLIST.md)", "",
        "## Where to start", "",
        "How far can a surface bend without stretching? [A flexible sphere](https://hexagonmath.org/2611.00534v1) pairs a geometric construction with a [Lean Challenge](https://github.com/Rogerhu12/continuous-flexibility). For a finite combinatorial proof, explore the [rank-five matroid verifier](https://github.com/zxcipo753/stanley-conjecture-all-rank-five-matroids). To compare a manuscript with a formal statement, follow the [Pisot correspondence guide](https://github.com/smilexiaoyu/formal-papers-2026/blob/485edd9b4e8e6631030c28d267f4d1120a91e65b/other/pisot/README.md).", "",
        "## Reading the evidence", "",
        "This first collection focuses on 2026 preprints by researchers in China and their collaborators. Related papers may overlap. We count a multipart series as one entry.", "",
        "| Label | What the linked sources document |", "| --- | --- |", 
        "| Paper | A manuscript and an account of AI involvement. Formal coverage is unconfirmed here. |",
        "| Lean | The authors or project team report a formal proof for the stated scope. |",
        "| In progress | A formalization project has a target and work remains. |", "",
        "The summaries describe claims at the linked versions. Inclusion carries no endorsement of correctness or priority. A proof checker tests a formal statement. Matching that statement to the published claim takes a separate review. We link [independent run records](VERIFICATION.md) when available.", "",
        "For Hexagon entries, see the manuscript page’s provenance statement for AI use. Hexagon identifiers and arXiv identifiers belong to separate catalogs."]
    for area, rows in groups.items():
        lines.extend(["",f"## {area}",""])
        if area == "Geometry":
            lines.extend(["For an $n$-dimensional manifold, write $s_n=n(n+1)/2$. Local embeddings work on a neighborhood of each point. Global embeddings use a single map on the entire manifold.",""])
        for r in rows:
            link = f" · [Code]({r['code']})" if r["code"] else ""
            source = f" · [AI source]({r['source']})" if r["source"] != r["paper"] else ""
            lines.extend([f"### [{r['title']}]({r['paper']})", "",
                f"{r['authors']} · **{r['status']}**{link}{source}","",r["claim"],"",
                f"**AI contribution** — {r['ai']}","",f"**Scope** — {r['scope']}",""])
        lines.append("[Back to top](#awesome-ai-for-math)")
    return "\n".join(lines)+"\n"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = render(json.loads((root/"papers.json").read_text(encoding="utf8")))
    target = root/"README.md"
    if args.check:
        if target.read_text(encoding="utf8") != output:
            raise SystemExit("Run python3 build.py to update README.md")
    else:
        target.write_text(output,encoding="utf8")
