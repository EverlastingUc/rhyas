"""Automated regression checks for published calculations; not a proof of physical viability."""
import csv
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import unittest

import numpy as np
from scipy.optimize import brentq

HERE=Path(__file__).resolve().parent
RESEARCH=HERE.parent
R2=RESEARCH/"r2-design-01"
R1=RESEARCH/"r1-center-03"
sys.path.insert(0,str(R2))
from static import centre,run
from threshold import eigen,shoot

def read(path):
    return json.loads(path.read_text())

class SymbolicChecks(unittest.TestCase):
    def execute(self,folder,script,marker=None):
        p=subprocess.run([sys.executable,str(folder/script)],cwd=folder,
                         env={**os.environ,"OPENBLAS_NUM_THREADS":"1"},capture_output=True,text=True,timeout=180)
        self.assertEqual(p.returncode,0,p.stdout+"\n"+p.stderr)
        if marker:self.assertIn(marker,p.stdout)
    def test_r1_recurrence(self):self.execute(RESEARCH/"r1-center-02","derive.py")
    def test_r1_exceptional(self):self.execute(RESEARCH/"r1-center-02","exceptional.py")
    def test_r1_tensor(self):self.execute(RESEARCH/"r1-center-02","tensor_check.py")
    def test_r1_series(self):self.execute(RESEARCH/"r1-center-02","series_check.py")
    def test_r1_symbolic(self):self.execute(R1,"symbolic_checks.py","mass squared spin0:")
    def test_r1_continuation(self):self.execute(R1,"validate_continuation.py","flat-space control passed")
    def test_r2_symbolic(self):self.execute(R2,"verify.py","normal-form direct reduced Euler residuals:")

class ArchiveChecks(unittest.TestCase):
    def test_r1_archive_preserves_failures(self):
        rows=read(R1/"continuation.json")+read(R1/"extended_scan.json")
        self.assertEqual(len(rows),26)
        self.assertEqual(sum("error" in r for r in rows),4)
        completed=[r for r in rows if r.get("status")==0]
        self.assertEqual(len(completed),2)
        for r in completed:
            self.assertEqual((r["u"],r["v"],r["K_end"],r["mass_end"]),(0,0,0,0))
        self.assertEqual(sum(r.get("status")==1 for r in rows),20)
    def test_r2_archive_case_count(self):
        rows=read(R2/"static.json")
        self.assertEqual(len(rows),7)
        self.assertEqual(sum(r.get("end")=="target" and r["K_end"]==0 for r in rows),2)
        self.assertEqual(sum(r.get("end")=="condition cutoff" for r in rows),5)
    def test_profile_matches_archived_trial(self):
        summary=read(HERE/"profile_summary.json")
        baseline=read(R2/"static.json")[1]
        with (HERE/"static_profile.csv").open() as f:rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),summary["steps"])
        x=np.array([[float(v) for v in row.values()] for row in rows])
        self.assertTrue(np.all(np.isfinite(x)))
        self.assertTrue(np.all(np.diff(x[:,0])>0))
        self.assertEqual(summary["end"],baseline["end"])
        for field in ["r_end","A_end","B_end","phi_end","K_end"]:
            self.assertTrue(np.isclose(summary[field],baseline[field],rtol=1e-4,atol=1e-8),field)
        for col,key in [("r","r_end"),("A","A_end"),("B","B_end"),("phi","phi_end"),("K","K_end")]:
            self.assertTrue(np.isclose(float(rows[-1][col]),summary[key],rtol=1e-9,atol=1e-12),col)
        self.assertTrue(all(float(row["A"])>0 and float(row["B"])>0 for row in rows))
    def test_figure_artifacts(self):
        for name in ("static-profile","scalarization-threshold","curvature-response"):
            text=(HERE/(name+".svg")).read_text()
            self.assertIn("<svg",text)
            self.assertIn("</svg>",text)

class R2SpectrumChecks(unittest.TestCase):
    def test_massless_shooting(self):
        q=brentq(shoot,.6,.9,xtol=1e-12)
        archived=read(R2/"threshold.json")["shoot_q"]
        self.assertAlmostEqual(q,archived,places=8)
        self.assertLess(abs(shoot(q)),1e-8)
        self.assertTrue(1/3<q<5/6)
    def test_massless_mesh_convergence(self):
        q=read(R2/"threshold.json")["shoot_q"]
        coarse=eigen(64);fine=eigen(512)
        self.assertLess(abs(fine-q),abs(coarse-q))
        self.assertLess(abs(fine-q),1e-6)
    def test_massive_thresholds(self):
        data=read(R2/"threshold.json")["eigenvalues"]
        for mu in (.05,.1,.25,.5,1.0):
            with self.subTest(mu=mu):
                q=eigen(256,mu,.005)
                ref=next(r["q"] for r in data if r["mu"]==mu and r["n"]==256 and r["z0"]==.005)
                self.assertTrue(np.isclose(q,ref,rtol=1e-7))
                self.assertGreater(q,1/3+4*mu*mu/3)
    def test_archived_mass_dependence(self):
        data=read(R2/"threshold.json")
        q=[data["shoot_q"]]+[r["q"] for r in data["eigenvalues"] if r["mu"]>0 and r["n"]==1024 and r["z0"]==.0025]
        self.assertTrue(np.all(np.diff(q)>0))

class R2StaticChecks(unittest.TestCase):
    def test_all_seven_archived_ivps(self):
        for r in read(R2/"static.json"):
            with self.subTest(p0=r["p0"],eta=r["eta"],m2=r["m2"],r0=r["r0"]):
                got=run(r["p0"],r["eta"],r["m2"],r["g"],r["r0"],rtol=r["rtol"])
                self.assertEqual(got["end"],r["end"])
                for key in ["r_end","A_end","B_end","phi_end","K_end","K_sampled_max"]:
                    self.assertTrue(np.isclose(got[key],r[key],rtol=1e-4,atol=1e-8),key)
    def test_centre_equations(self):
        for p,eta,m2,g in [(0,1,.1,.1),(.5,1,.1,.1),(.5,0,.1,.1),(.1,1,.1,.1),(.5,1,0,.1),(.5,1,0,0)]:
            with self.subTest(p=p,eta=eta,m2=m2,g=g):
                a,b,c,t=centre(p,eta,m2,g)
                F=eta*p*math.exp(-p*p/2);V=m2*p*p/2+g*p**4/4;Vp=m2*p+g*p**3
                self.assertLess(max(abs(-V/2+24*b*c*F-3*b),abs(V/2-16*a*c*F+2*a+b),abs(-Vp+24*a*b*F+6*c)),1e-10)
                self.assertAlmostEqual(t,1-8*F*c,places=9)
    def test_de_sitter_constant_scalar(self):
        p=1.;m2=g=1.;V=.75;Vp=2.;eta=3*Vp/(2*V*V*math.exp(-.5))
        a,b,c,t=centre(p,eta,m2,g)
        self.assertAlmostEqual(a,-V/6,places=9);self.assertAlmostEqual(b,-V/6,places=9)
        self.assertAlmostEqual(c,0,places=9);self.assertAlmostEqual(t,1,places=9)

if __name__=="__main__":unittest.main(verbosity=2)
