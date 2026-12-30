"""Reproduce archived R2 static profile and eigenvalue diagnostic plots."""
import csv
import json
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE=Path(__file__).resolve().parent
DESIGN=HERE.parent/"r2-design-01"
sys.path.insert(0,str(DESIGN))
from static import run

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                     "axes.grid":True,"grid.alpha":.22,"axes.titleweight":"bold",
                     "svg.fonttype":"none","svg.hashsalt":"rhyas-r2-easy-01",
                     "figure.facecolor":"white","axes.facecolor":"white"})
BLUE="#146488"; ORANGE="#c04a26"; GREEN="#16795e"; GRAY="#555c65"

def save(fig,name):
    fig.savefig(HERE/(name+".svg"),metadata={"Date":None},format="svg")
    plt.close(fig)

def main():
    profile=[]
    result=run(.5,1,.1,.1,.005,rtol=1e-9,profile=profile)
    archived=json.loads((DESIGN/"static.json").read_text())[1]
    assert result["end"]==archived["end"]=="condition cutoff"
    for field in ["r_end","A_end","B_end","phi_end","K_end"]:
        assert np.isclose(result[field],archived[field],rtol=1e-4,atol=1e-8),field
    with (HERE/"static_profile.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(profile[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows({k:format(v,".12g") for k,v in row.items()} for row in profile)
    (HERE/"profile_summary.json").write_text(json.dumps(result,indent=2)+"\n")
    p={k:np.array([row[k] for row in profile]) for k in profile[0]}
    fig,ax=plt.subplots(2,2,figsize=(9,6.1),layout="constrained")
    fig.suptitle("R2 static centre continuation (one illustrative IVP)",fontsize=15,weight="bold")
    ax[0,0].plot(p["r"],p["A"],color=BLUE,label="A(r)")
    ax[0,0].plot(p["r"],p["B"],color=ORANGE,label="B(r)")
    ax[0,0].set(ylabel="Metric coefficients",title="Static metric")
    ax[0,0].legend(frameon=False)
    ax[0,1].plot(p["r"],p["phi"],color=GREEN)
    ax[0,1].set(ylabel="Scalar field φ",title="Scalar amplitude")
    ax[1,0].semilogy(p["r"],p["K"],color=BLUE)
    ax[1,0].set(ylabel="K ℓP⁴ (log scale)",title="Sampled Kretschmann curvature")
    ax[1,1].semilogy(p["r"],p["scaled_cond"],color=ORANGE)
    ax[1,1].axhline(1e6,color=GRAY,ls="--",label="Numerical cutoff")
    ax[1,1].set(ylabel="Row-scaled condition number",title="Static solver conditioning")
    ax[1,1].legend(frameon=False)
    for a in ax.flat:
        a.set_xlabel("Areal radius r / ℓP")
        a.axvline(result["r_end"],color=GRAY,ls=":",lw=1)
        a.set_xlim(0,result["r_end"]*1.035)
    fig.text(.5,.012,"p₀=0.5, η=1, m²ℓP²=gℓP²=0.1; stops at r/ℓP ≈ 6.55808. No horizon crossing.",ha="center",fontsize=9)
    # Reserve the footer outside the plotting area.
    fig.get_layout_engine().set(rect=(0,.055,1,.945))
    save(fig,"static-profile")
    data=json.loads((DESIGN/"threshold.json").read_text())
    rows=[r for r in data["eigenvalues"] if r["mu"]==0]
    mrows=[r for r in data["eigenvalues"] if r["mu"]>0 and r["n"]==1024 and r["z0"]==.0025]
    mu=np.array([0.]+[r["mu"] for r in mrows]); q=np.array([data["shoot_q"]]+[r["q"] for r in mrows])
    fig,ax=plt.subplots(1,2,figsize=(9,3.8),layout="constrained")
    fig.suptitle("Schwarzschild scalarization: spectral onset, not an NST",fontsize=14,weight="bold")
    ax[0].plot(mu,q,"o-",color=BLUE,label="First zero-mode estimate")
    xx=np.linspace(0,1,100)
    ax[0].plot(xx,1/3+4*xx**2/3,"--",color=GRAY,label="Sufficient no-growth bound")
    ax[0].set(xlabel="Scalar mass μ = mM",ylabel="Critical coupling q",title="Mass dependence")
    ax[0].legend(frameon=False,fontsize=8)
    ax[1].loglog([r["n"] for r in rows],[abs(r["q"]-data["shoot_q"]) for r in rows],"o-",color=GREEN)
    ax[1].set(xlabel="Galerkin elements (log scale)",ylabel="Absolute difference in q",title="Massless mesh refinement")
    ax[1].text(.05,.05,f"Shooting q = {data['shoot_q']:.10f}",transform=ax[1].transAxes,fontsize=9)
    save(fig,"scalarization-threshold")
    x=np.linspace(2,6,240)
    fig,ax=plt.subplots(1,2,figsize=(9,3.7),layout="constrained")
    fig.suptitle("Curvature and scalar response on a fixed GR exterior",fontsize=14,weight="bold")
    ax[0].semilogy(x,48/x**6,color=BLUE)
    ax[0].set(xlabel="r / M",ylabel="G_B M⁴ = K M⁴",title="Schwarzschild invariant")
    for qcol,col in [(0.4,GRAY),(.7256128492643509,BLUE),(1.,ORANGE)]:
        ax[1].plot(x,.1**2-48*qcol/x**6,label=f"q={qcol:.3f}",color=col)
    ax[1].axhline(0,color=GREEN,ls="--",lw=1)
    ax[1].set(xlabel="r / M",ylabel="m_eff² M²",title="Local scalar mass (μ = 0.1)")
    ax[1].legend(frameon=False,fontsize=8)
    save(fig,"curvature-response")
    print(f"Saved {len(profile)} accepted samples and 3 figures; endpoint matched archive.")
if __name__=="__main__":main()
