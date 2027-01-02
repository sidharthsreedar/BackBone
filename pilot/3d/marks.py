# Step 1. Cut out every vertebra and mark up to 23 matching points on it, from the seven parts.
import sys,glob,numpy as np,nibabel as nib,pickle
from scipy import ndimage as nd
from multiprocessing import Pool
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from parts import levels_from_bodies,levels_from_outlines,LEVELS,MIXED
S='work/parts/'
def marks(x,k):
    """17 matching points on one vertebra. Left and right are split along the line between the pedicles."""
    c=x[k==1].mean(0); ped=x[k==2]; m=ped[:,0]<np.median(x[k==1][:,0]); L,R=ped[m].mean(0),ped[~m].mean(0)
    lr=(R-L)/np.linalg.norm(R-L); back=x[(k==3)|(k==4)].mean(0)-c; back-=back@lr*lr; back/=np.linalg.norm(back); up=np.cross(lr,-back); up*=np.sign(up[2])
    P={'body':c,'pedL':L,'pedR':R,'lam':x[k==3].mean(0)}
    if (k==4).sum()>20:
        s=x[k==4]; P['sp']=s.mean(0); d=(s-c)@back; P['spTip']=s[d>np.percentile(d,95)].mean(0)
    for n,v in (('tp',5),('sap',6),('iap',7)):
        q=x[k==v]; side=(q-c)@lr
        for t,mm in (('L',side<0),('R',side>=0)):
            if mm.sum()>20:
                P[n+t]=q[mm].mean(0)
                if n=='tp': d=abs(side[mm]); P['tpTip'+t]=q[mm][d>np.percentile(d,92)].mean(0)
    b=x[k==1]-c
    for n,a in (('lr',lr),('ap',back),('up',up)):
        d=b@a
        for t,g in (('-',d<np.percentile(d,6)),('+',d>np.percentile(d,94))): P['b'+n+t]=c+b[g].mean(0)
    return P
def one(s):
    i=nib.load(S+s+'_parts.nii.gz'); p=np.asanyarray(i.dataobj).astype(np.uint8); b=np.asanyarray(nib.load(S+s+'_bones.nii.gz').dataobj).astype(np.uint8); z=np.array(i.header.get_zooms()[:3],float)
    l=levels_from_bodies(p,z) if s in MIXED else levels_from_outlines(p,b,z); out={}
    for L,v in LEVELS.items():
        m=(l==v)&(p>0); lab,n=nd.label(m,np.ones((3,3,3))); m=lab==np.bincount(lab.ravel())[1:].argmax()+1
        idx=np.argwhere(m); lo=np.maximum(idx.min(0)-8,0); hi=np.minimum(idx.max(0)+9,p.shape); sl=tuple(slice(a,c) for a,c in zip(lo,hi))
        org=i.affine[:3,3]+lo*z; x=i.affine[:3,3]+idx*z
        out[L]=dict(parts=np.where(m,p,0)[sl].astype(np.uint8),origin=org,zoom=z,marks=marks(x,p[tuple(idx.T)]))
    pickle.dump(out,open(f'work/c/{s}.pkl','wb')); return s
if __name__=='__main__':
    ss=sorted(f.split('/')[-1][:7] for f in glob.glob(S+'*_parts.nii.gz'))
    with Pool(2) as P: print(len(list(P.imap_unordered(one,ss))))
