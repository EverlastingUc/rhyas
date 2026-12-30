"""Cross-check transformed numerical normal form against previous direct radial variation."""
import numpy as np
import mpmath as m
from continuation import equations,invariants,rhs,coefficients,run
import tensor_check as t

def test():
    for rs in ('.71','1.03'):
        r=m.mpf(rs);x=float(r*r); al=float(t.alpha); be=float(t.beta)
        a=[-.12+.04*x-.006*x*x]+[.04*x-.006*(2**i)*x*x for i in range(1,5)]
        b=[-.21+.05*x+.002*x*x]+[.05*x+.002*(2**i)*x*x for i in range(1,4)]
        y=np.array(a[:4]+b[:3])
        ea,eb,deb=equations(x,y,al,be,a[4],b[3])
        ref_A,ref_B=t.reduced(r)
        ref_DB=r/2*m.diff(lambda r:t.reduced(r)[1],r)
        errors=[abs(float(ref_A)-ea),abs(float(ref_B)-eb),abs(float(ref_DB)-deb)]
        assert max(errors)<2e-12
        dy=rhs(np.log(x),y,al,be)
        ea2,_,deb2=equations(x,y,al,be,dy[3],dy[6])
        assert max(abs(ea2),abs(deb2))<1e-10
        print("r",rs,"off-shell direct errors",errors,"normal-form residuals",[ea2,deb2])
    a,b=coefficients(0,0,1,1)
    row=run(0,0,1.,1.,a,b,.12,12)
    assert row["status"]==0 and row["K_end"]==0 and row["mass_end"]==0
    print("flat-space control passed")
if __name__=='__main__':test()
