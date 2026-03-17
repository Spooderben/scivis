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


if __name__ == '__main__':
    main()
