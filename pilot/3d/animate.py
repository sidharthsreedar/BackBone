# Step 5. The turning versions: python animate.py spine|each|parts [dark,light]
import sys,glob,os,subprocess,numpy as np
from r3d import *; from scipy import ndimage as nd; from PIL import Image,ImageDraw,ImageFont; import imageio_ffmpeg
LV=['L1','L2','L3','L4','L5']; COL={'erector_spinae':'#56B4E9','multifidus':'#E69F00','psoas':'#009E73','quadratus_lumborum':'#CC79A7'}; NM={'multifidus':'Multifidus','erector_spinae':'Erector spinae','psoas':'Psoas','quadratus_lumborum':'Quadratus lumborum'}; BONE='#EFE6D2'
PC=[None,'#EFE6D2','#56B4E9','#E8590C','#F0C808','#4C6EF5','#CC79A7','#2F9E74']; PN=[None,'Body','Pedicles','Lamina','Spinous process','Transverse processes','Superior articular','Inferior articular']
TH={'dark':('#0d1117','#e6edf3'),'light':('#ffffff','#1f2328')}; A='assets/'; F=lambda n,b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),n)
T={L:np.load(f'work/tmpl_{L}.npz') for L in LV}; V={L:surface(d['T'],d['lo'],float(d['H']),smooth=25,band=.08) for L,d in T.items()}
def muscles():
    m=np.load('work/muscles.npz'); lo,H=m['lo'],float(m['H']); zz=lo[2]+np.arange(m['multifidusa'].shape[2])*H; b=[V[L].GetBounds() for L in LV]; top=max(x[5] for x in b); bot=min(x[4] for x in b); cap=np.minimum(top-zz,zz-bot)
    # bone wins where the averages touch
    bone=np.full(m['multifidusa'].shape,-20.,np.float32)
    for d in T.values():
        g=np.stack(np.meshgrid(*[np.arange(k) for k in bone.shape],indexing='ij')); bone=np.maximum(bone,nd.map_coordinates(d['T'],[(lo[i]+g[i]*H-d['lo'][i])/float(d['H']) for i in range(3)],order=1,cval=-7.))
    out={}; ks=[k for k in m.files if k[:-1] in COL]; al={k:m[k] for k in ks}
    for k in ks:
        other=np.max([al[j] for j in ks if j!=k],0); f=np.minimum(np.minimum(al[k],cap),-bone-.3); f=np.minimum(f,(al[k]-other)/2-.15); out[k]=surface(f,lo,H,smooth=40,band=.04)
    return out
def ao(S,r=18): b=vtk.vtkRenderStepsPass(); o=vtk.vtkSSAOPass(); o.SetRadius(r); o.SetBias(1.2 if r>10 else 1.); o.SetKernelSize(128); o.BlurOn(); o.SetDelegatePass(b); S.r.SetPass(o)
def turn(objs,c,h,W,Hh,bg,angles,el,r=18,ss=2):
    S=Scene(W,Hh,bg,ss); ao(S,r)
    for pd,col in objs:
        if col is None:
            m=vtk.vtkPolyDataMapper(); m.SetInputData(pd); m.SetScalarModeToUsePointData(); m.SetColorModeToDirectScalars(); a=S.add(pd,BONE); a.SetMapper(m)
        else: S.add(pd,col,spec=.12)
    o=[]
    for az in angles: S.cam(c,az,h,el=el); o.append(S.shot())
    return o
def gif(fr,path,fps=15,colors=128):
    w,h=fr[0].size; p=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-filter_complex',f'split[a][b];[a]palettegen=max_colors={colors}:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle','-loop','0',path],stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(f.convert('RGB').tobytes())
    p.stdin.close(); p.wait(); print(path.split('/')[-1],round(os.path.getsize(path)/1e6,2),'MB',flush=True)
def legend(W,items,bg,ink,rows=1,size=14):
    im=Image.new('RGB',(W,rows*26+10),bg); d=ImageDraw.Draw(im); per=-(-len(items)//rows); f=F(size)
    for r in range(rows):
        row=items[r*per:(r+1)*per]; w=sum(20+d.textlength(t,font=f)+22 for t,_ in row)-22; x=(W-w)/2; y=8+r*26
        for t,c in row: d.ellipse((x,y+2,x+13,y+15),fill=c,outline=ink if c==BONE else None); d.text((x+20,y),t,font=f,fill=ink); x+=20+d.textlength(t,font=f)+22
    return im
def stack(a,b,bg): o=Image.new('RGB',(max(a.width,b.width),a.height+b.height),bg); o.paste(a,((o.width-a.width)//2,0)); o.paste(b,((o.width-b.width)//2,a.height)); return o
if __name__=='__main__':
    what=sys.argv[1]; b=np.array([V[L].GetBounds() for L in LV]); c=np.array([(b[:,0].min()+b[:,1].max())/2,(b[:,2].min()+b[:,3].max())/2,(b[:,4].min()+b[:,5].max())/2]); hgt=b[:,5].max()-b[:,4].min()
    themes=sys.argv[2].split(',') if len(sys.argv)>2 else ['dark','light']
    for th in themes:
        bg,ink=TH[th]
        if what=='still':
            M=muscles(); B=[(V[L],BONE) for L in LV]; fs=turn([(p,COL[k[:-1]]) for k,p in M.items()]+B,c,hgt*1.3,420,460,bg,(20,160,250),8)+turn(B,c,hgt*1.15,420,460,bg,(30,),8); o=Image.new('RGB',(1680,460)); [o.paste(f,(i*420,0)) for i,f in enumerate(fs)]; o.save('/tmp/still.png')
        if what=='spine':
            M=muscles(); B=[(V[L],BONE) for L in LV]; n=54; az=[i*360/n for i in range(n)]; W,Hh=500,520
            full=turn([(p,COL[k[:-1]]) for k,p in M.items()]+B,c,hgt*1.36,W,Hh,bg,az,7); bones=turn(B,c,hgt*1.36,W,Hh,bg,az,7); k=8; fr=[]
            for i in range(2*n): w=min(1,max(0,(i-(n-k))/k)) if i<n else min(1,max(0,1-(i-(2*n-k))/k)); j=i%n; fr.append(full[j] if w==0 else bones[j] if w==1 else Image.blend(full[j],bones[j],w*w*(3-2*w)))
            lg=legend(W,[(NM[m],COL[m]) for m in ('multifidus','erector_spinae','psoas','quadratus_lumborum')],bg,ink,1,12); gif([stack(f,lg,bg) for f in fr],A+f'lumbar-spin-{th}.gif')
        if what=='each':
            n=48; az=[i*360/n+20 for i in range(n)]; cols=[]
            for L in LV: q=V[L].GetBounds(); cols.append(turn([(V[L],BONE)],[(q[0]+q[1])/2,(q[2]+q[3])/2,(q[4]+q[5])/2],80,200,170,bg,az,22,r=12,ss=3))
            fr=[]
            for i in range(n):
                o=Image.new('RGB',(1000,200),bg); d=ImageDraw.Draw(o)
                for j,L in enumerate(LV): o.paste(cols[j][i],(j*200,0)); d.text((j*200+100,184),L,font=F(17,True),fill=ink,anchor='mm')
                fr.append(o)
            gif(fr,A+f'vertebrae-spin-{th}.gif')
        if what=='parts':
            L='L3'; d=T[L]; S=np.load(f'work/prob_{L}.npz')['S'].astype(np.float32); pd=surface(d['T'],d['lo'],float(d['H']),smooth=25,band=.08); pts=vtk_to_numpy(pd.GetPoints().GetData()); g=((pts-d['lo'])/float(d['H'])).T; pr=np.stack([nd.map_coordinates(S[k],g,order=1,mode='nearest') for k in range(1,8)]); w=pr**14; w/=w.sum(0); rg=(w.T@np.array([rgb(x) for x in PC[1:]])*255).astype(np.uint8)
            a=numpy_to_vtk(rg,deep=True,array_type=vtk.VTK_UNSIGNED_CHAR); a.SetName('c'); pd.GetPointData().SetScalars(a); q=pd.GetBounds(); n=48; lg=legend(560,[(PN[k],PC[k]) for k in range(1,8)],bg,ink,2,12); fr=[stack(f,lg,bg) for f in turn([(pd,None)],[(q[0]+q[1])/2,(q[2]+q[3])/2,(q[4]+q[5])/2],92,480,380,bg,[i*360/n+20 for i in range(n)],24,r=12)]; gif(fr,A+f'parts-spin-{th}.gif',colors=220)
