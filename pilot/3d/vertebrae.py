# Step 2. The average of one vertebra (python vertebrae.py L3). Line everyone up by the points, then bend each
# bone onto the average, and repeat. The average position of each point keeps the average size and curve of the spine.
import pickle,glob,sys,time,numpy as np,SimpleITK as sitk
from scipy import ndimage as nd
from multiprocessing import Pool
LV=['L1','L2','L3','L4','L5']; files=sorted(glob.glob('work/c/sub-*.pkl')); H=1.1
def rigid(a,b,scale=False):
    ca,cb=a.mean(0),b.mean(0); U,s,Vt=np.linalg.svd((a-ca).T@(b-cb)); D=np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))]); R=Vt.T@D@U.T; return R,cb-R@ca
def affine(a,b,reg=.02):
    ca,cb=a.mean(0),b.mean(0); A,B=a-ca,b-cb; R,_=rigid(a,b); AR=A@R.T; lam=reg*np.trace(AR.T@AR)/3
    M=np.linalg.solve(AR.T@AR+lam*np.eye(3),AR.T@B+lam*np.eye(3)).T@R; return M,cb-M@ca
def mean_marks():
    Ms=[]; 
    for f in files:
        d=pickle.load(open(f,'rb')); Ms.append({(L,k):v for L in LV for k,v in d[L]['marks'].items()})
    keys=sorted(set.intersection(*[set(m) for m in Ms])); allk=sorted(set.union(*[set(m) for m in Ms]))
    X=[np.array([m[k] for k in keys]) for m in Ms]; M=X[0]-X[0].mean(0)
    for _ in range(20):
        T=[rigid(x,M) for x in X]; N=np.mean([x@R.T+t for x,(R,t) in zip(X,T)],0); N-=N.mean(0); R0,t0=rigid(N,M); M=N@R0.T+t0
    T=[rigid(x,M) for x in X]
    return {k:np.mean([R@m[k]+t for m,(R,t) in zip(Ms,T) if k in m],0) for k in allk}
def sdf(m,z): return (nd.distance_transform_edt(m,sampling=z)-nd.distance_transform_edt(~m,sampling=z))
def load(a):
    f,L,M,lo,n=a; d=pickle.load(open(f,'rb'))[L]; ks=[k for k in d['marks'] if (L,k) in M]; src=np.array([d['marks'][k] for k in ks]); dst=np.array([M[(L,k)] for k in ks])
    A,t=affine(src,dst); Ai=np.linalg.inv(A); z=d['zoom']; s=sdf(d['parts']>0,z)
    # template grid point g -> world lo+H*g -> subject world Ai(w-t) -> voxel
    S=np.diag(1/z)@Ai*H; off=(Ai@(lo-t)-d['origin'])/z
    out=nd.affine_transform(s.astype(np.float32),S,off,output_shape=tuple(n),order=1,cval=-12.); out*=np.linalg.det(A)**(1/3)
    return np.clip(out,-7,7).astype(np.float32)
def im(a): i=sitk.GetImageFromArray(a.transpose(2,1,0)); i.SetSpacing((H,H,H)); return i
def demon(a):
    f,L,T=a; mv=np.load(f'work/c/aff_{L}_{f[-11:-4]}.npy').astype(np.float32)
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1); F=im(T); m=im(mv); D=None
    for sh,it in ((2,25),(1,18)):
        g=sitk.FastSymmetricForcesDemonsRegistrationFilter(); g.SetNumberOfIterations(it); g.SetStandardDeviations(1.6 if sh==2 else 1.5); g.SetMaximumUpdateStepLength(2)
        f_=sitk.Shrink(F,[sh]*3) if sh>1 else F; m_=sitk.Resample(m,f_,sitk.Transform(),sitk.sitkLinear,-7.) if sh>1 else m
        D=g.Execute(f_,m_,sitk.Resample(D,f_)) if D is not None else g.Execute(f_,m_)
    D=sitk.Cast(sitk.Resample(D,F),sitk.sitkVectorFloat64); dv=sitk.GetArrayFromImage(D).transpose(2,1,0,3).astype(np.float32); w=sitk.Resample(m,F,sitk.DisplacementFieldTransform(D),sitk.sitkLinear,-7.)
    return sitk.GetArrayFromImage(w).transpose(2,1,0),dv
if __name__=='__main__':
    L=sys.argv[1]; M=mean_marks(); pickle.dump(M,open('work/marks.pkl','wb')); P=np.array([v for k,v in M.items() if k[0]==L]); lo=P.min(0)-14; n=np.ceil((P.max(0)+14-lo)/H).astype(int); t0=time.time()
    with Pool(2) as pool:
        A=[]
        for f,a in zip(files,pool.imap(load,[(f,L,M,lo,n) for f in files])): np.save(f'work/c/aff_{L}_{f[-11:-4]}.npy',a.astype(np.float16)); A.append(a)
        T=np.mean(A,0).astype(np.float32); print(L,n,f'{time.time()-t0:.0f}s',(T>0).sum()*H**3/1000,np.mean([(a>0).sum() for a in A])*H**3/1000,flush=True); del A
        for it in range(2):
            S=np.zeros(T.shape); DD=np.zeros(T.shape+(3,))
            for w,d in pool.imap_unordered(demon,[(f,L,T) for f in files]): S+=w; DD+=d
            S/=len(files); DD/=len(files); D=sitk.GetImageFromArray((-DD).transpose(2,1,0,3),isVector=True); D.SetSpacing((H,H,H))
            T=sitk.GetArrayFromImage(sitk.Resample(im(S.astype(np.float32)),im(T),sitk.DisplacementFieldTransform(D),sitk.sitkLinear,-7.)).transpose(2,1,0).astype(np.float32); print(it,f'{time.time()-t0:.0f}s',(T>0).sum()*H**3/1000,abs(DD).mean().round(3),flush=True)
    np.savez_compressed(f'work/tmpl_{L}.npz',T=T,lo=lo,H=H)
