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
    func.AddPoint(val - 0.1, 0.0)
    func.AddPoint(val, opac)
    func.AddPoint(4000, opac)
    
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
    func.AddPoint(center, opac)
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
    num_points = max(20, smoothness * 2)
    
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


def interesting_visualization(func: vtk.vtkPiecewiseFunction, colorfunc: vtk.vtkColorTransferFunction) -> None:
    """
    Task 2: Create an interesting visualization showing different tissue types
    This visualization shows brain structures while keeping skull visible for context
    """
    
    # Clear existing functions
    func.RemoveAllPoints()
    colorfunc.RemoveAllPoints()
    
    # Background - transparent
    func.AddPoint(0, 0.0)
    func.AddPoint(50, 0.0)
    
    # Soft tissue / Skin - invisible for this visualization
    func.AddPoint(100, 0.0)
    func.AddPoint(200, 0.0)
    func.AddPoint(300, 0.0)

    # Brain tissue - highlighted and visible (only surface)
    func.AddPoint(400, 0.4)
    func.AddPoint(800, 0.0)
    func.AddPoint(1200, 0.0)

    # Bone/Skull - semi-transparent for context
    func.AddPoint(1500, 0.05)
    func.AddPoint(1800, 0.4)
    func.AddPoint(2500, 0.6)
    func.AddPoint(4000, 0.4)
    
    # Color mapping for different tissue types
    colorfunc.AddRGBPoint(0, 0.0, 0.0, 0.0)
    colorfunc.AddRGBPoint(400, 0.8, 0.6, 0.4)     
    colorfunc.AddRGBPoint(1800, 1.0, 1.0, 1.0)
    colorfunc.AddRGBPoint(2500, 1.0, 1.0, 1.0)
    colorfunc.AddRGBPoint(4000, 0.9, 0.9, 0.9)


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
    
    print(f"Scalar range: {scalar_range}")

    renderer = vtk.vtkRenderer()
    renderer.SetBackground(colors.GetColor3d("BackGroundColor"))

    # Create the RendererWindow
    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)
    render_window.SetSize(800, 800)

    # Create the RendererWindowInteractor and display the vtk_file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)
    render_window.SetWindowName('SCIVIS EX6 - Task 2: Interesting Visualization')

    mapper_volume = vtk.vtkSmartVolumeMapper()
    mapper_volume.SetBlendModeToComposite()
    mapper_volume.SetInputData(output)

    volume_prop = vtk.vtkVolumeProperty()
    volume_prop.ShadeOn()
    volume_prop.SetInterpolationTypeToLinear()

    opacity = vtk.vtkPiecewiseFunction()
    color = vtk.vtkColorTransferFunction()

    interesting_visualization(opacity, color)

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


if __name__ == '__main__':
    main()