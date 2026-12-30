"""Follow the four r=200 survivors to r=1000, still in a static coordinate patch."""
from scan import case
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
def main():
    rows=[]
    survivors=[r for r in json.loads((HERE/"extended_targets.json").read_text()) if r["status"]=="target"]
    for r in survivors:
        row=case(r["p0"],r["eta"],r["m2"],r["g"],r["root"],"far target",rmax=1000.,max_step=.2)
        rows.append(row);print(row["eta"],row["status"],row.get("r_end"),flush=True)
    r=survivors[1]
    row=case(r["p0"],r["eta"],r["m2"],r["g"],r["root"],"far refinement",rmax=1000.,rtol=2e-9,max_step=.1)
    rows.append(row);print(row["eta"],row["status"],row.get("r_end"),flush=True)
    (HERE/"extended_far.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
if __name__=="__main__":main()
