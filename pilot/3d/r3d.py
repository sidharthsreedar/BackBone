# Drawing tools used by the scripts below.
import numpy as np,vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
def surface(vol,org,sp,level=0.,smooth=30,band=.06,keep=.0,dec=0.):
    vol=np.pad(vol.astype(np.float32),2,constant_values=float(vol.min())); sp=np.broadcast_to(np.asarray(sp,float),3); org=np.asarray(org,float)-2*sp
    g=vtk.vtkImageData(); g.SetDimensions(*vol.shape); g.SetSpacing(*sp); g.SetOrigin(*org); g.GetPointData().SetScalars(numpy_to_vtk(vol.ravel(order='F'),deep=True))
    c=vtk.vtkFlyingEdges3D(); c.SetInputData(g); c.SetValue(0,level); c.ComputeNormalsOff(); f=c
    k=vtk.vtkPolyDataConnectivityFilter(); k.SetInputConnection(f.GetOutputPort()); k.SetExtractionModeToLargestRegion(); f=k
    if smooth: s=vtk.vtkWindowedSincPolyDataFilter(); s.SetInputConnection(f.GetOutputPort()); s.SetNumberOfIterations(smooth); s.SetPassBand(band); s.NonManifoldSmoothingOn(); s.NormalizeCoordinatesOn(); s.BoundarySmoothingOff(); f=s
    if dec: q=vtk.vtkQuadricDecimation(); q.SetInputConnection(f.GetOutputPort()); q.SetTargetReduction(dec); f=q
    n=vtk.vtkPolyDataNormals(); n.SetInputConnection(f.GetOutputPort()); n.SplittingOff(); n.ConsistencyOn(); n.AutoOrientNormalsOn(); n.Update(); return n.GetOutput()
def rgb(h): return [int(h[i:i+2],16)/255 for i in (1,3,5)]
class Scene:
    def __init__(s,w,h,bg,ss=1):
        s.r=vtk.vtkRenderer(); s.w=vtk.vtkRenderWindow(); s.w.SetOffScreenRendering(1); s.w.SetSize(w*ss,h*ss); s.w.SetMultiSamples(0); s.w.AddRenderer(s.r); s.size=(w,h); s.r.SetBackground(*rgb(bg)); s.r.UseFXAAOn(); s.r.UseDepthPeelingOn(); s.r.SetMaximumNumberOfPeels(8)
        s.r.AutomaticLightCreationOff()
        for pos,i,c in (((-.7,.9,1),.95,(1,.98,.95)),((1,.15,.7),.42,(.85,.92,1)),((.1,-.4,-1),.35,(1,1,1)),((0,.1,1),.22,(1,1,1))): l=vtk.vtkLight(); l.SetLightTypeToCameraLight(); l.SetPosition(*pos); l.SetFocalPoint(0,0,0); l.SetIntensity(i); l.SetColor(*c); s.r.AddLight(l)
        s.a=[]
    def ssao(s,rad): b=vtk.vtkRenderStepsPass(); o=vtk.vtkSSAOPass(); o.SetRadius(rad); o.SetBias(rad*.02); o.SetKernelSize(96); o.BlurOn(); o.SetDelegatePass(b); s.r.SetPass(o)
    def add(s,pd,color,op=1.,spec=.18,power=18):
        m=vtk.vtkPolyDataMapper(); m.SetInputData(pd); m.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(m); p=a.GetProperty(); p.SetColor(*rgb(color)); p.SetInterpolationToPhong(); p.SetSpecular(spec); p.SetSpecularPower(power); p.SetAmbient(.16); p.SetDiffuse(.88); p.SetOpacity(op); s.r.AddActor(a); s.a.append(a); return a
    def cam(s,center,az,height,el=8,dist=1400):
        a,e=np.radians(az),np.radians(el); d=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)]); c=s.r.GetActiveCamera(); c.SetFocalPoint(*center); c.SetPosition(*(np.asarray(center)+dist*d)); c.SetViewUp(0,0,1); c.ParallelProjectionOff(); c.SetViewAngle(np.degrees(2*np.arctan(height/2/dist))); s.r.ResetCameraClippingRange()
    def shot(s):
        s.w.Render(); f=vtk.vtkWindowToImageFilter(); f.SetInput(s.w); f.ReadFrontBufferOff(); f.SetInputBufferTypeToRGB(); f.Update(); o=f.GetOutput(); d=o.GetDimensions(); a=vtk_to_numpy(o.GetPointData().GetScalars()).reshape(d[1],d[0],3)[::-1]
        from PIL import Image; i=Image.fromarray(a.copy()); return i if i.size==tuple(s.size) else i.resize(s.size,Image.LANCZOS)
