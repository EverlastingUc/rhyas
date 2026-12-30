"""R2 medium regression suite; verify mathematical/numerical artifacts, not physical conjectures."""
from pathlib import Path
import json, math, unittest
import numpy as np
from centre_analytic import roots,normal,series4,direct_verify,symbolic,calc
from horizon import slopes
from spectrum import spectrum,onset
from scan import run
HERE=Path(__file__).resolve().parent
def data(name):return json.loads((HERE/name).read_text())

class CentreTests(unittest.TestCase):
    def test_symbolic_determinants(self):symbolic()
    def test_independent_normal_form(self):
        for r in data("centre_examples.json"):
            with self.subTest(p=r["p0"],eta=r["eta"],m2=r["m2"],g=r["g"]):
                cc=direct_verify(r["p0"],r["eta"],r["m2"],r["g"],r["root"])
                for key,val in cc.items():self.assertTrue(np.isclose(val,r["quartic"][key],atol=1e-11,rtol=1e-7))
    def test_exact_de_sitter_coefficients(self):
        row=data("centre_examples.json")[-1]
        self.assertLess(max(map(abs,row["quartic"].values())),1e-12)
        self.assertAlmostEqual(row["root"]["K"],.375,places=12)
    def test_quartic_residual_improves(self):
        p=.5; eta=1.;m2=g=.1
        root=min(roots(p,eta,m2,g),key=lambda v:abs(v["t"]-1))
        a,b,c=[root[k] for k in ("a","b","c")]
        cc=series4(p,eta,m2,g,root)
        errors={}
        for r in [.1,.05]:
            for n in [2,4]:
                B=1+b*r*r;P=p+c*r*r;Y=2*c*r;Bp=2*b*r;Yp=2*c
                if n==4:
                    B+=cc["b4"]*r**4;P+=cc["c4"]*r**4
                    Y+=4*cc["c4"]*r**3;Bp+=4*cc["b4"]*r**3;Yp+=12*cc["c4"]*r*r
                _,_,M,R,_=calc(r,B,P,Y,eta,m2,g)
                errors[r,n]=np.max(np.abs(np.linalg.solve(M,R.reshape(2))-[Bp,Yp]))
        self.assertLess(errors[.1,4],errors[.1,2]/1000)
        self.assertLess(errors[.05,4],errors[.1,4]/10)
    def test_root_polynomial_archive(self):
        grid=data("scan.json")["root_grid"]
        self.assertEqual(len(grid),60)
        for r in grid:
            rr=roots(r["p0"],r["eta"],r["m2"],r["g"])
            self.assertEqual(len(rr),len(r["roots"]))
            self.assertTrue(np.allclose([x["t"] for x in rr],[x["t"] for x in r["roots"]],rtol=1e-7,atol=1e-9))

class HorizonTests(unittest.TestCase):
    def test_horizon_polynomial_examples(self):
        for row in data("horizon_examples.json"):
            rr,disc=slopes(row["h"],row["phi_h"],row["eta"],row["m2"],row["g"])
            self.assertEqual(len(rr),len(row["roots"]))
            self.assertTrue(np.isclose(disc,row["discriminant"],rtol=1e-9,atol=1e-10))
            for a,b in zip(rr,row["roots"]):
                self.assertTrue(np.isclose(a["y_h"],b["y_h"],rtol=1e-8,atol=1e-10))
                self.assertEqual(a["ordinary_exterior"],b["ordinary_exterior"])
                self.assertLess(abs(a["residual"]),1e-7)
    def test_zero_potential_and_gr(self):
        rr,_=slopes(2,0,1,.1,.1)
        self.assertEqual(len(rr),1);self.assertAlmostEqual(rr[0]["b1"],.5);self.assertAlmostEqual(rr[0]["y_h"],0.)
        rr,disc=slopes(1,.5,1,0,0);self.assertEqual(rr,[]);self.assertLess(disc,0)

class ScanTests(unittest.TestCase):
    def test_preserve_all_scan_outcomes(self):
        from collections import Counter
        a=data("scan.json")["runs"];b=data("extended_targets.json");c=data("extended_far.json")
        self.assertEqual(len(a),89);self.assertEqual(len(b),19);self.assertEqual(len(c),5)
        self.assertEqual(Counter(x["status"] for x in a),{"target":21,"condition cutoff":36,"curvature cutoff":26,"no real ordinary root":6})
        self.assertEqual(Counter(x["status"] for x in b),{"condition cutoff":15,"target":4})
        self.assertEqual(set(x["status"] for x in c),{"condition cutoff"})
        self.assertTrue(all(r["B_end"]>0 and r["A_end"]>0 for r in a+b+c if "B_end" in r))
    def test_refined_reference_solution(self):
        a=data("scan.json")["runs"][-3:]
        self.assertTrue(all(r["status"]=="condition cutoff" for r in a))
        self.assertLess(max(r["r_end"] for r in a)-min(r["r_end"] for r in a),1e-6)
        r=a[0];got=run(r["p0"],r["eta"],r["m2"],r["g"],r["root"],r["r0"],r["rmax"],r["rtol"],r["order"],r["max_step"])
        self.assertEqual(got["status"],r["status"])
        self.assertAlmostEqual(got["r_end"],r["r_end"],places=5)
    def test_flat_control(self):
        root=roots(0,1,.1,.1)[0]
        got=run(0,1,.1,.1,root,rmax=1.)
        self.assertEqual(got["status"],"target");self.assertAlmostEqual(got["K_max"],0.)

class SpectrumTests(unittest.TestCase):
    def test_growth_estimate(self):
        r=spectrum(1.,0.,.1,250,300)
        ref=next(x["coarse"] for x in data("spectrum.json")["modes"] if x["coarse"]["q"]==1 and x["coarse"]["mu"]==0)
        self.assertAlmostEqual(r["gamma_M"],ref["gamma_M"],places=7)
        self.assertLess(r["omega2_M2"],0.)
    def test_mass_threshold(self):
        r=onset(.25,512,.008)
        ref=data("spectrum.json")["critical_masses"][3]["coarse"]
        self.assertAlmostEqual(r["s"],ref["s"],places=7)
    def test_recorded_spectral_convergence(self):
        d=data("spectrum.json")
        self.assertEqual(len(d["modes"]),18)
        for r in d["modes"]:
            a,b=r["coarse"],r["fine"]
            if b["omega2_M2"]<-1e-5:self.assertLess(abs(a["omega2_M2"]-b["omega2_M2"]),max(1e-6,.02*abs(b["omega2_M2"])))
        ss=[r["fine"]["s"] for r in d["critical_masses"]]
        self.assertTrue(np.all(np.diff(ss)<0))

if __name__=="__main__":unittest.main(verbosity=2)
