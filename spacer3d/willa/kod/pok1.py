from pokoj import *
# box: x0,x1,ysuf,ypod,z0,z1 (uklad pierwszego zdjecia)
POK={'salon':(['b20','b21'],[-.05,3.42,-1.04,1.16,-.75,4.72]),
'duza':(['b26','b27'],[-1.33,1.02,-.88,.68,-.62,3.37]),
'kuchnia':(['b18','b19'],[-2.98,.07,-1.29,1.58,-.9,2.98]),
'zolta':(['b24'],[-1.77,.30,-1.03,.655,-.55,1.96]),
'morska':(['b25'],[-.31,2.39,-1.29,.835,-.6,1.79]),
'drew1':(['b28'],[-1.12,.20,-1.5,.555,-.75,2.16]),
'drew2':(['b29'],[-1.92,.17,-1.45,.625,-.7,2.66]),
'laz1':(['b22'],[-1.04,.78,-.86,1.08,-.5,1.79]),
'laz2':(['b23'],[-1.33,.16,-1.2,1.0,-.45,1.64])}
if __name__=='__main__':
    for rm in sys.argv[1:]:
        n,box=POK[rm];F=[foto(n[0])]+[para_f(n[0],b) for b in n[1:]]
        for f in F:przyklej(f,box)
        for k in range(6):T,m=tekst(rm,box,F,k)
        print(rm,flush=True)
