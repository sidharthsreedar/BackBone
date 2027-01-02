# Step 4. Which of the seven parts each point of the average vertebra belongs to, by vote.
import pickle,sys,numpy as np; from scipy import ndimage as nd
sys.argv=['x']; from vertebrae import files,affine; M=pickle.load(open('work/marks.pkl','rb'))
for L in ('L1','L2','L3','L4','L5'):
    t=np.load(f'work/tmpl_{L}.npz'); lo,H,n=t['lo'],float(t['H']),t['T'].shape; S=np.zeros((8,)+n,np.float32)
    for f in files:
        d=pickle.load(open(f,'rb'))[L]; ks=[k for k in d['marks'] if (L,k) in M]; A,o=affine(np.array([d['marks'][k] for k in ks]),np.array([M[(L,k)] for k in ks])); Ai=np.linalg.inv(A); z=d['zoom']
        p=d['parts']; _,ix=nd.distance_transform_edt(p==0,sampling=z,return_indices=True); near=p[tuple(ix)]
        g=nd.affine_transform(near,np.diag(1/z)@Ai*H,(Ai@(lo-o)-d['origin'])/z,output_shape=n,order=0,mode='nearest')
        for k in range(1,8): S[k]+=g==k
    S/=len(files); np.savez_compressed(f'work/prob_{L}.npz',S=np.stack([nd.gaussian_filter(s,1.) for s in S]).astype(np.float16)); print(L,flush=True)
