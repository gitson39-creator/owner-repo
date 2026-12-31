from pary import *
import sklad
def tri(a,b,t):
    q,p=PARY[a,b];k=C();ca,cb=k[a],k[b];p=np.asarray(p,'f8');pa=p[:,:2]/[1000,1000/ca['asp']];pb=p[:,2:]/[1000,1000/cb['asp']]
    da=pkt_kier(ca,pa);db=pkt_kier(cb,pb)@rot('y',q*np.pi/2).T;da/=np.linalg.norm(da,axis=1,keepdims=True);db/=np.linalg.norm(db,axis=1,keepdims=True)
    # da*x - db*y = t
    X=np.array([np.linalg.lstsq(np.stack([u,-v],1),t,rcond=None)[0] for u,v in zip(da,db)])
    ra=np.array([np.linalg.norm(probka(sklad.Qf(a),x)) for x in pa]);rb=np.array([np.linalg.norm(probka(sklad.Qf(b),x)) for x in pb]);return X,ra,rb,da,db
if __name__=="__main__":
  for a,b in PARY:
      q,t,s=para(a,b);X,ra,rb,da,db=tri(a,b,t);print(' z aparatu a: tri',X[:,0].round(2),'moge',ra.round(2),'iloraz',(X[:,0]/ra).round(2));print(' z aparatu b: tri',X[:,1].round(2),'moge',rb.round(2),'iloraz',(X[:,1]/rb).round(2))
      Pa=da*X[:,:1];print(' pkt y',Pa[:,1].round(2),'x',Pa[:,0].round(2),'z',Pa[:,2].round(2))
