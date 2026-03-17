import vtk


def main():
    colors = vtk.vtkNamedColors()
    color_bg = map(lambda x: x / 255.0, [255, 255, 255, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    # file_name = 'task1.vtk'
    file_name = 'vfhead-ct-small.vti'

    # Read the source file.
    reader = vtk.vtkXMLImageDataReader()
    reader.SetFileName(file_name)
    reader.Update()  # Needed because of GetScalarRange
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    # Task 1: Create the contour filter
    contour = vtk.vtkContourFilter()
    contour.SetInputConnection(reader.GetOutputPort())
    contour.SetValue(0, 1150)  # Bone density value for CT head data

    # Get Z-dimension extent
    bounds = output.GetBounds()
    z_min, z_max = bounds[4], bounds[5]
    z_extent = z_max - z_min

    # Create clipping plane
    clip_plane = vtk.vtkPlane()
    clip_plane.SetOrigin(0, 0, z_max)
    clip_plane.SetNormal(0, 0, -1)

    # Create clip filter
    clipper = vtk.vtkClipPolyData()
    clipper.SetInputConnection(contour.GetOutputPort())
    clipper.SetClipFunction(clip_plane)

    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputConnection(clipper.GetOutputPort())
    mapper.SetScalarRange(scalar_range)

    actor = vtk.vtkActor()
    actor.SetMapper(mapper)

    # Create the Renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.ResetCamera()
    renderer.SetBackground(colors.GetColor3d("Silver"))

    # Create the RendererWindow
    renderer_window = vtk.vtkRenderWindow()
    renderer_window.SetSize((800, 600))
    renderer_window.AddRenderer(renderer)

    # Create the RendererWindowInteractor and display the vti file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(renderer_window)

    # Task 2: Slider Contour
    def contour_callback(obj, event):
        value = obj.GetRepresentation().GetValue()
        contour.SetValue(0, value)
        renderer_window.Render()

    slider_rep = vtk.vtkSliderRepresentation2D()
    slider_rep.SetMinimumValue(scalar_range[0])
    slider_rep.SetMaximumValue(scalar_range[1])
    slider_rep.SetValue(1337)
    slider_rep.SetTitleText("Contour Value")
    slider_rep.GetPoint1Coordinate().SetCoordinateSystemToNormalizedDisplay()
    slider_rep.GetPoint1Coordinate().SetValue(0.1, 0.1)
    slider_rep.GetPoint2Coordinate().SetCoordinateSystemToNormalizedDisplay()
    slider_rep.GetPoint2Coordinate().SetValue(0.4, 0.1)
    slider_rep.SetSliderLength(0.02)
    slider_rep.SetSliderWidth(0.03)
    slider_rep.SetEndCapLength(0.01)
    slider_rep.SetTitleHeight(0.02)
    slider_rep.SetLabelHeight(0.02)
    slider_rep.SetLabelFormat("%.0f")

    slider_widget = vtk.vtkSliderWidget()
    slider_widget.SetInteractor(interactor)
    slider_widget.SetRepresentation(slider_rep)
    slider_widget.SetAnimationModeToAnimate()
    slider_widget.EnabledOn()
    slider_widget.AddObserver("InteractionEvent", contour_callback)

    # Task 3: Slider Z Plane highest value 207
    def clip_callback(obj, event):
        z_value = obj.GetRepresentation().GetValue()
        clip_plane.SetOrigin(0, 0, z_value)
        renderer_window.Render()

    z_slider_rep = vtk.vtkSliderRepresentation2D()
    z_slider_rep.SetMinimumValue(z_min)
    z_slider_rep.SetMaximumValue(z_max)
    z_slider_rep.SetValue(z_max)
    z_slider_rep.SetTitleText("Clip Z")
    z_slider_rep.GetPoint1Coordinate().SetCoordinateSystemToNormalizedDisplay()
    z_slider_rep.GetPoint1Coordinate().SetValue(0.1, 0.25)
    z_slider_rep.GetPoint2Coordinate().SetCoordinateSystemToNormalizedDisplay()
    z_slider_rep.GetPoint2Coordinate().SetValue(0.4, 0.25)
    z_slider_rep.SetSliderLength(0.02)
    z_slider_rep.SetSliderWidth(0.03)
    z_slider_rep.SetEndCapLength(0.01)
    z_slider_rep.SetTitleHeight(0.02)
    z_slider_rep.SetLabelHeight(0.02)
    z_slider_rep.SetLabelFormat("%.1f")

    z_slider_widget = vtk.vtkSliderWidget()
    z_slider_widget.SetInteractor(interactor)
    z_slider_widget.SetRepresentation(z_slider_rep)
    z_slider_widget.SetAnimationModeToAnimate()
    z_slider_widget.EnabledOn()
    z_slider_widget.AddObserver("InteractionEvent", clip_callback)

    interactor.Initialize()
    interactor.Start()


if __name__ == '__main__':
    main()