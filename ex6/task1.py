import vtk
import csv
import math
from typing import List


def constant(colorval: List[float], opac: float, scalar_range: List[float], func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    """Constant opacity and color across the entire scalar range"""
    func.AddPoint(scalar_range[0], opac)
    func.AddPoint(scalar_range[1], opac)
    
    colorfunc.AddRGBPoint(scalar_range[0], colorval[0], colorval[1], colorval[2])
    colorfunc.AddRGBPoint(scalar_range[1], colorval[0], colorval[1], colorval[2])


def step(val: float, colorval: List[float], opac: float, func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    """Step function: 0 opacity below threshold, opac above threshold"""
    func.AddPoint(0, 0.0)
    func.AddPoint(val - 0.1, 0.0)  # Small epsilon to avoid numerical issues
    func.AddPoint(val, opac)
    func.AddPoint(4000, opac)  # High value to cover range
    
    # Constant color
    colorfunc.AddRGBPoint(0, colorval[0], colorval[1], colorval[2])
    colorfunc.AddRGBPoint(4000, colorval[0], colorval[1], colorval[2])


def rect(val1: float, val2: float, colorval1: List[float], colorval2: List[float], opac: float, func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    """Rectangle function: opac inside interval [val1, val2], 0 outside"""
    # Ensure val1 < val2
    if val1 > val2:
        val1, val2 = val2, val1
        colorval1, colorval2 = colorval2, colorval1
    
    # Opacity: 0 -> opac -> 0
    func.AddPoint(0, 0.0)
    func.AddPoint(val1 - 0.1, 0.0)
    func.AddPoint(val1, opac)
    func.AddPoint(val2, opac)
    func.AddPoint(val2 + 0.1, 0.0)
    func.AddPoint(4000, 0.0)
    
    # Linear color interpolation between the two colors
    colorfunc.AddRGBPoint(0, colorval1[0], colorval1[1], colorval1[2])
    colorfunc.AddRGBPoint(val1, colorval1[0], colorval1[1], colorval1[2])
    colorfunc.AddRGBPoint(val2, colorval2[0], colorval2[1], colorval2[2])
    colorfunc.AddRGBPoint(4000, colorval2[0], colorval2[1], colorval2[2])


def hat(val1: float, val2: float, colorval1: List[float], colorval2: List[float], opac: float, func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    """Hat/triangle function: 0 outside interval, opac at center, linear interpolation"""
    # Ensure val1 < val2
    if val1 > val2:
        val1, val2 = val2, val1
        colorval1, colorval2 = colorval2, colorval1
    
    center = (val1 + val2) / 2.0
    
    # Triangle shape: 0 -> opac -> 0
    func.AddPoint(0, 0.0)
    func.AddPoint(val1 - 0.1, 0.0)
    func.AddPoint(val1, 0.0)
    func.AddPoint(center, opac)  # Peak at center
    func.AddPoint(val2, 0.0)
    func.AddPoint(val2 + 0.1, 0.0)
    func.AddPoint(4000, 0.0)
    
    # Linear color interpolation
    colorfunc.AddRGBPoint(0, colorval1[0], colorval1[1], colorval1[2])
    colorfunc.AddRGBPoint(val1, colorval1[0], colorval1[1], colorval1[2])
    colorfunc.AddRGBPoint(center, (colorval1[0] + colorval2[0])/2, (colorval1[1] + colorval2[1])/2, (colorval1[2] + colorval2[2])/2)
    colorfunc.AddRGBPoint(val2, colorval2[0], colorval2[1], colorval2[2])
    colorfunc.AddRGBPoint(4000, colorval2[0], colorval2[1], colorval2[2])


def smoothstep(x, edge0, edge1):
    """Smoothstep function implementation"""
    # Clamp x to [0, 1]
    t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def bump(val1: float, val2: float, colorval1: List[float], colorval2: List[float], opac: float, smoothness: int, func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    """Smooth bump function using smoothstep"""
    # Ensure val1 < val2
    if val1 > val2:
        val1, val2 = val2, val1
        colorval1, colorval2 = colorval2, colorval1
    
    center = (val1 + val2) / 2.0
    width = val2 - val1
    
    # Create smooth bump with specified number of sample points
    num_points = max(20, smoothness * 2)  # More points for smoother curves
    
    # Add points before the bump
    func.AddPoint(0, 0.0)
    func.AddPoint(val1 - width * 0.1, 0.0)
    
    # Create the smooth bump
    for i in range(num_points + 1):
        t = i / float(num_points)
        x = val1 + t * (val2 - val1)
        
        # Use smoothstep to create smooth transitions
        # Create a symmetric bump by using two smoothsteps
        if x <= center:
            # Rising edge
            opacity_val = smoothstep(x, val1, center) * opac
        else:
            # Falling edge
            opacity_val = smoothstep(val2, x, center) * opac
        
        func.AddPoint(x, opacity_val)
    
    # Add points after the bump
    func.AddPoint(val2 + width * 0.1, 0.0)
    func.AddPoint(4000, 0.0)
    
    # Smooth color interpolation
    num_color_points = 10
    for i in range(num_color_points + 1):
        t = i / float(num_color_points)
        x = val1 + t * (val2 - val1)
        
        # Interpolate colors
        r = colorval1[0] + t * (colorval2[0] - colorval1[0])
        g = colorval1[1] + t * (colorval2[1] - colorval1[1])
        b = colorval1[2] + t * (colorval2[2] - colorval1[2])
        
        colorfunc.AddRGBPoint(x, r, g, b)
    
    # Add boundary colors
    colorfunc.AddRGBPoint(0, colorval1[0], colorval1[1], colorval1[2])
    colorfunc.AddRGBPoint(4000, colorval2[0], colorval2[1], colorval2[2])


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

    constant([1, 1, 0], 0.02, scalar_range, opacity, color)

    volume_prop.SetScalarOpacity(opacity)
    volume_prop.SetColor(color)

    actor_volume = vtk.vtkVolume()
    actor_volume.SetMapper(mapper_volume)
    actor_volume.SetProperty(volume_prop)
    actor_volume.RotateX(90)
    actor_volume.RotateZ(130)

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