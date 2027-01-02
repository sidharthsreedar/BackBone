# Step 6. The STL files in assets/.
import sys; sys.argv=['x']; exec(open(__import__('pathlib').Path(__file__).with_name('animate.py')).read().split("if __name__")[0])
def save(pd,f,dec):
    t=vtk.vtkTriangleFilter(); t.SetInputData(pd); d=vtk.vtkQuadricDecimation(); d.SetInputConnection(t.GetOutputPort()); d.SetTargetReduction(dec); w=vtk.vtkSTLWriter(); w.SetFileTypeToBinary(); w.SetFileName(A+f); w.SetInputConnection(d.GetOutputPort()); w.Write(); print(f,os.path.getsize(A+f)//1024,'KB')
def join(l):
    a=vtk.vtkAppendPolyData(); [a.AddInputData(x) for x in l]; a.Update(); return a.GetOutput()
for L in LV: save(V[L],f'{L}.stl',.55)
M=muscles(); save(join(V.values()),'lumbar-spine.stl',.72); save(join(list(V.values())+list(M.values())),'lumbar-spine-and-muscles.stl',.72)
m=vtk.vtkMassProperties()
for L in LV: m.SetInputData(V[L]); m.Update(); print(L,round(m.GetVolume()/1000,1))
for k,p in M.items(): m.SetInputData(p); m.Update(); print(k,round(m.GetVolume()/1000,1))
