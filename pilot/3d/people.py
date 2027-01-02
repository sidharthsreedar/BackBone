# One card per person: two scan pictures and three 3D views.
import sys,glob,os,pickle,numpy as np,nibabel as nib
from r3d import *; from scipy import ndimage as nd; from PIL import Image,ImageDraw,ImageFont
BG='#0d1117'; COL={'multifidus':'#E69F00','erector_spinae':'#56B4E9','psoas':'#009E73','quadratus_lumborum':'#CC79A7'}; IDS={'multifidus':(5101,5102),'erector_spinae':(5111,5112),'psoas':(5121,5122),'quadratus_lumborum':(5131,5132)}; BONE='#EFE6D2'
OUTD='work/cards'; os.makedirs(OUTD+'/thumb',exist_ok=True)
F=lambda n,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),n)
def find(s,k):
    f=glob.glob(f'work/outlines/**/{s}_{k}.nii.gz',recursive=True); return f[0] if f else None
def person(s):
    """3D surfaces: the five cleaned vertebrae (the raw outlines for the four people without five), and the muscles beside them"""
    M={}; pk=f'work/c/{s}.pkl'; fm=find(s,'muscles')
    def surf(m,sig,z,org,pad=5):
        o=nd.find_objects(m.astype(np.uint8))[0]; lo=np.array([u.start for u in o]); g=nd.gaussian_filter(np.pad(m[o].astype(np.float32),pad),sig/z); return surface(g,org+(lo-pad)*z,z,level=.5,smooth=40,band=.05)
    if os.path.exists(pk):
        d=pickle.load(open(pk,'rb')); M={f'bone{L}':surf(v['parts']>0,1.25,v['zoom'],v['origin']) for L,v in d.items()}
    else:
        i=nib.load(find(s,'bones')); a=np.asanyarray(i.dataobj).astype(np.uint8); z=np.array(i.header.get_zooms()[:3],float); lab,n=nd.label((a>=27)&(a<=31),np.ones((3,3,3))); sz=np.bincount(lab.ravel()); sz[0]=0; M['bone']=surf(np.isin(lab,np.where(sz*z.prod()/1000>8)[0]),1.25,z,i.affine[:3,3])
    b=np.array([p.GetBounds() for p in M.values()]); lo,hi=b[:,::2].min(0),b[:,1::2].max(0)
    if fm:
        i=nib.load(fm); m=np.asanyarray(i.dataobj).astype(np.int32); z=np.array(i.header.get_zooms()[:3],float); zz=i.affine[2,3]+np.arange(m.shape[2])*z[2]; cut=(zz>=lo[2])&(zz<=hi[2])
        for k,ids in IDS.items():
            for j,v in enumerate(ids):
                x=(m==v)&cut; l,n=nd.label(x)
                if n: s_=np.bincount(l.ravel()); s_[0]=0; x=l==s_.argmax()
                if x.sum()*z.prod()/1000>2: M[k+str(j)]=surf(x,1.8,z,i.affine[:3,3])
    return M,(lo+hi)/2,hi[2]-lo[2]
def views(M,c,h,W,H,angles,ss=2,pad=1.3,muscle=1.):
    S=Scene(W,H,BG,ss); S.ssao(14)
    b_=vtk.vtkRenderStepsPass(); o=vtk.vtkSSAOPass(); o.SetRadius(18); o.SetBias(1.2); o.SetKernelSize(128); o.BlurOn(); o.SetDelegatePass(b_); S.r.SetPass(o)
    for k,p in M.items():
        if k.startswith('bone'): S.add(p,BONE)
        elif muscle: S.add(p,COL[k[:-1]],spec=.1)
    r=[]
    for az,el in angles: S.cam(c,az,h*pad,el=el); r.append(S.shot())
    return r
def scan(s):
    im=Image.open(f'work/check_pictures/{s}.jpg').convert('RGB'); a=np.asarray(im.crop((11,33,476,498))).astype(int); col=(a.max(2)-a.min(2)>60)&(a.max(2)>90); ys,xs=np.where(nd.binary_opening(col,np.ones((3,3)))); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2; r=max(xs.max()-xs.min(),ys.max()-ys.min())/2*1.22
    ax=im.crop((int(11+cx-r),int(33+cy-r),int(11+cx+r),int(33+cy+r))); sd=im; p=f'work/parts/{s}.jpg'; return ax,sd,(Image.open(p).convert('RGB') if os.path.exists(p) else None)
def sidecrop(im):
    """the scan from the side, cropped to L1-L5 only"""
    a=np.asarray(im).astype(int); w=a[:,569:1034].min(2)<245; r=np.where(w.mean(1)>.6)[0]; run=max(np.split(r,np.where(np.diff(r)>1)[0]+1),key=len); sd=im.crop((569,int(run[0])+1,1034,int(run[-1]))); a=np.asarray(sd).astype(int)
    col=nd.binary_opening((a[...,0]-a[...,2]>45)&(abs(a[...,0]-a[...,1])<45)&(a.max(2)>110),np.ones((3,3))); lab,n=nd.label(col); sz=np.bincount(lab.ravel()); sz[0]=0; ys,xs=np.where(np.isin(lab,np.where(sz>25)[0]))
    y0,y1=np.percentile(ys,.5),np.percentile(ys,99.5); h=(y1-y0)*1.13; cy=(y0+y1)/2; top=int(max(cy-h/2,0)); bot=int(min(cy+h/2,sd.height)); cw=(bot-top)*.72; cx=(np.percentile(xs,1)+np.percentile(xs,99))/2; x0=int(min(max(cx-cw*.46,0),sd.width-cw)); return sd.crop((x0,top,int(x0+cw),bot))
def card(s,note=''):
    M,c,h=person(s); v=views(M,c,h,290,360,[(18,6),(162,6)],pad=1.42)+views({k:p for k,p in M.items() if k.startswith('bone')},c,h,200,360,[(38,8)],pad=1.22); ax,sd,full=scan(s); H=360; C=Image.new('RGB',(360+10+260+290+290+200,H+34),BG); x=0
    for im,w in ((ax.resize((360,360),Image.LANCZOS),360),(sidecrop(sd).resize((260,360),Image.LANCZOS),260)): C.paste(im,(x,34)); x+=w+10
    x-=10
    for im in v: C.paste(im,(x,34)); x+=im.width
    d=ImageDraw.Draw(C); d.text((2,7),s,font=F(17,True),fill='#e6edf3'); d.text((88,9),note,font=F(14),fill='#d29922')
    C.save(f'{OUTD}/{s}.jpg',quality=86,optimize=True,progressive=True); views(M,c,h,110,170,[(0,4)],ss=3,pad=1.12)[0].save(f'{OUTD}/thumb/{s}.png'); return M
if __name__=='__main__':
    NOTE={'sub-009':'four lumbar vertebrae, left out','sub-074':'four lumbar vertebrae, left out','sub-026':'six lumbar vertebrae, left out','sub-050':'six lumbar vertebrae, left out'}
    for s in sys.argv[1:] or [f'sub-{i:03d}' for i in range(100)]:
        try: card(s,NOTE.get(s,'')); print(s,flush=True)
        except Exception as e: print(s,'FAILED',repr(e)[:200],flush=True)
