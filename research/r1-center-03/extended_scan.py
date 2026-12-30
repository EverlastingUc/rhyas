"""Determinant-threshold refinement and limited additional couplings."""
import json
from pathlib import Path
from continuation import coefficients,run
rows=[]
cases=[
    (-.1,-.1,1.,1.,.08,2e-10,2e-4),
    (-.1,-.1,1.,1.,.08,2e-10,2e-6),
    (-.1,-.1,1.,1.,.08,2e-10,2e-7),
    (-.1,-.1,1.,.1,.12,1e-8,2e-5),
    (-.1,-.1,1.,.5,.12,1e-8,2e-5),
    (-.1,-.1,1.,2.,.12,1e-8,2e-5),
    (-.1,-.1,1.,0.,.12,1e-8,2e-5),
    (-.1,-.1,-1.,1.,.12,1e-8,2e-5),
    (-.01,.01,1.,1.,.12,1e-8,2e-5),
    (.01,-.01,1.,1.,.12,1e-8,2e-5),
]
for u,v,al,be,r0,rtol,cut in cases:
    try:
        a,b=coefficients(u,v,al,be,5)
        row=run(u,v,al,be,a,b,r0,12.,rtol,cut)
    except Exception as exc:
        row=dict(u=u,v=v,alpha=al,beta=be,r0=r0,rtol=rtol,det_cut=cut,error=repr(exc))
    if 'error' in row:
        # Keep failed attempts and record conservative static-patch retry.
        rows.append(row)
        print(json.dumps(row),flush=True)
        try:row=run(u,v,al,be,a,b,r0,12.,rtol,cut,static_cut=.05,max_step=.02)
        except Exception as exc:row=dict(u=u,v=v,alpha=al,beta=be,r0=r0,rtol=rtol,det_cut=cut,static_cut=.05,max_step=.02,error=repr(exc))
    rows.append(row)
    print(json.dumps(row),flush=True)
    Path('extended_scan.json').write_text(json.dumps(rows,indent=2)+'\n')
