"""Extend every nonflat grid target to a larger finite radius; bounded runtime."""
import json
from pathlib import Path
from collections import Counter
from scan import case
HERE=Path(__file__).resolve().parent
def main():
    base=json.loads((HERE/"scan.json").read_text())
    rows=[]
    for row in base["runs"]:
        if row["tag"]!="primary" or row["status"]!="target":continue
        p,e,m,g=(row[k] for k in ("p0","eta","m2","g"))
        r=case(p,e,m,g,row["root"],"extended target",rmax=200.)
        rows.append(r)
        (HERE/"extended_targets.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
        print(p,e,m,g,r["status"],r.get("r_end"),flush=True)
    print(Counter(r["status"] for r in rows))
if __name__=="__main__":main()
