import vtk
import csv
from typing import List


def constant(colorval: List[float], opac: float, scalar_range: List[float], func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    # this is an example how the parameters can be used
    # func.AddPoint(0, opac)
    # colorfunc.AddRGBPoint(0, colorval[0], colorval[1], colorval[2])
    pass


def step(val: float, colorval: List[float], opac: float, func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    pass


def rect(val1: float, val2: float, colorval1: List[float], colorval2: List[float], opac: float, func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    pass


def hat(val1: float, val2: float, colorval1: List[float], colorval2: List[float], opac: float, func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    pass


def bump(val1: float, val2: float, colorval1: List[float], colorval2: List[float], opac: float, smoothness: int, func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    pass


def main():
    global render_window, volume_prop, actor_volume, scalar_range
    colors = vtk.vtkNamedColors()
    color_bg = map(lambda x: x / 255.0, [255, 255, 255, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    file_segment = '../ex4/vfhead-ct-small.vti'
    reader = vtk.vtkXMLImageDataReader()
    reader.SetFileName(file_segment)
    reader.Update()
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    renderer = vtk.vtkRenderer()
    renderer.SetBackground(colors.GetColor3d("BackGroundColor"))

    # Create the RendererWindow
    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)
    render_window.SetSize(800, 800)

    # Create the RendererWindowInteractor and display the vtk_file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)
    interactor.RemoveObservers("KeyPressEvent")
    interactor.RemoveObservers("CharEvent")
    interactor.AddObserver('KeyPressEvent', keypress_callback, 1.0)
    render_window.SetWindowName('SCIVIS EX6')

    render_window.Render()

    mapper_volume = vtk.vtkSmartVolumeMapper()
    mapper_volume.SetBlendModeToComposite()
    mapper_volume.SetInputData(output)

    volume_prop = vtk.vtkVolumeProperty()
    volume_prop.ShadeOn()
    volume_prop.SetInterpolationTypeToLinear()

    opacity = vtk.vtkPiecewiseFunction()
    color = vtk.vtkColorTransferFunction()

    # call your transfer functions

    volume_prop.SetScalarOpacity(opacity)
    volume_prop.SetColor(color)

    actor_volume = vtk.vtkVolume()
    actor_volume.SetMapper(mapper_volume)
    actor_volume.SetProperty(volume_prop)
    actor_volume.RotateX(90)
    actor_volume.RotateZ(130)

    # this may fix OpenGL warnings you might get
    # mapper_volume.SetRequestedRenderModeToRayCast()
    renderer.AddViewProp(actor_volume)
    renderer.ResetCamera()
    render_window.Render()
    interactor.Start()
    
def keypress_callback(obj, ev):
    key = obj.GetKeySym()
    if key == '1':
        update_rendering(1)
    elif key == '2':
        update_rendering(2)
    elif key == '3':
        update_rendering(3)
    elif key == '4':
        update_rendering(4)
    elif key == '5':
        update_rendering(5)
    elif key == '6':
        update_rendering(6)
    elif key == '7':
        update_rendering(7)
    else:
        pass
        
def update_rendering(testcase):
    global volume_prop, actor_volume, scalar_range, render_window
    opacity = vtk.vtkPiecewiseFunction()
    color = vtk.vtkColorTransferFunction()
    if testcase == 1:
        constant([1,1,0], 0.02, scalar_range, opacity, color) #test constant function (alpha)

    elif testcase == 2:
        step(1500, [1,1,0], 0.5, opacity, color) #test step function (alpha)

    elif testcase == 3:
        rect(1500, 2000, [1,1,0], [1,1,0], 0.5, opacity, color) #test rect and rect vs step (alpha)

    elif testcase == 4:
        rect(1200, 2200, [1,0,0], [0,0,1], 0.4, opacity, color) #test colors

    elif testcase == 5:
        hat(1500, 2000, [1,1,0], [1,1,0], 0.5, opacity, color) #test hat and hat vs rect (alpha)

    elif testcase == 6:
        bump(1500, 2000, [1,1,0], [1,1,0], .5, 20, opacity, color) #test bump and bump vs hat (alpha)

    elif testcase == 7:
        bump(1500, 2000, [1,1,0], [1,1,0], .5, 1, opacity, color) #test smoothness

    else:
        print("Undefined Transferfunction state!")
        return

    volume_prop = vtk.vtkVolumeProperty()
    volume_prop.ShadeOn()
    volume_prop.SetInterpolationTypeToLinear()
    volume_prop.SetScalarOpacity(opacity)
    volume_prop.SetColor(color)
    actor_volume.SetProperty(volume_prop)
    render_window.Render()


if __name__ == '__main__':
    main()
