# Step 3. The average of the eight muscles (left and right of four), bent along with the average spine.
import glob,pickle,sys,time,numpy as np,nibabel as nib
from scipy import ndimage as nd; from scipy.interpolate import RBFInterpolator
from multiprocessing import Pool
sys.argv=['x']; from vertebrae import LV
MUS={'multifidus':(5101,5102),'erector_spinae':(5111,5112),'psoas':(5121,5122),'quadratus_lumborum':(5131,5132)}
M=pickle.load(open('work/marks.pkl','rb')); P=np.array(list(M.values())); lo=np.array([P[:,0].mean()-125,P[:,1].min()-45,P[:,2].min()-12]); hi=np.array([P[:,0].mean()+125,P[:,1].max()+25,P[:,2].max()+12]); H=2.0; n=np.ceil((hi-lo)/H).astype(int)
def one(f):
    s=f.split('/')[-1][:7]; d=pickle.load(open(f'work/c/{s}.pkl','rb')); src={(L,k):v for L in LV for k,v in d[L]['marks'].items()}; K=[k for k in M if k in src]
    g=np.stack(np.meshgrid(*[np.arange(0,m+3,4) for m in n],indexing='ij'),-1); W=lo+g.reshape(-1,3)*H
    Y=RBFInterpolator(np.array([M[k] for k in K]),np.array([src[k] for k in K]),kernel='linear',degree=1,smoothing=25)(W).reshape(g.shape)
    full=np.stack([nd.zoom(Y[...,i],[(4*(a-1)+1)/a for a in g.shape[:3]],order=1)[:n[0],:n[1],:n[2]] for i in range(3)])
    i=nib.load(f); a=np.asanyarray(i.dataobj); z=np.array(i.header.get_zooms()[:3],float); o=i.affine[:3,3]; vx=(full-o[:,None,None,None])/z[:,None,None,None]
    b=[slice(max(int(v.min())-3,0),min(int(v.max())+4,m)) for v,m in zip(vx,a.shape)]; a=a[tuple(b)]; vx=vx-np.array([q.start for q in b])[:,None,None,None]; out={}
    for k,ids in MUS.items():
        for sd,v in zip('ab',ids):
            m=a==v; lab,c=nd.label(m); 
            if c>1: m=lab==np.bincount(lab.ravel())[1:].argmax()+1
            q=nd.find_objects(m.astype(np.uint8))[0]; pad=(20/z).astype(int); q=tuple(slice(max(u.start-e,0),u.stop+e) for u,e in zip(q,pad)); m=m[q]   # only the box around this muscle
            s_=nd.distance_transform_edt(m,sampling=z)-nd.distance_transform_edt(~m,sampling=z); out[k+sd]=np.clip(nd.map_coordinates(s_.astype(np.float32),vx-np.array([u.start for u in q])[:,None,None,None],order=1,mode='constant',cval=-20),-20,20).astype(np.float16)
    return s,out
if __name__=='__main__':
    bad={'sub-009','sub-026','sub-050','sub-074'}; fs=[f for f in sorted(glob.glob('work/outlines/**/*_muscles.nii.gz',recursive=True)) if f.split('/')[-1][:7] not in bad]; t=time.time(); S={};V={}; N=0
    with Pool(2) as pool:
        for s,o in pool.imap_unordered(one,fs):
            N+=1
            for k,v in o.items(): S[k]=S.get(k,0)+v.astype(np.float32); V.setdefault(k,[]).append((v>0).sum()*H**3/1000)
            if N%20==0: print(N,f'{time.time()-t:.0f}s',flush=True)
    out={}
    for k in S:
        m=S[k]/N; tgt=np.mean(V[k]); lev=np.sort(m.ravel())[::-1][int(tgt*1000/H**3)]; out[k]=(m-lev).astype(np.float32); print(k,round(tgt,1),'zero level',round(float((m>0).sum()*H**3/1000),1),'shift',round(float(lev),2))
    np.savez_compressed('work/muscles.npz',lo=lo,H=H,N=N,**out)
