import vtk

def main():
    # Define different Colors
    colors = vtk.vtkNamedColors()

    color_bg = map(lambda x: x / 255.0, [13, 3, 7, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    # Create cylinder from a vtkCylinderSource and set parameters
    cylinder_source = vtk.vtkCylinderSource()
    cylinder_source.SetCenter(0.0, 0.0, 0.0)
    cylinder_source.SetRadius(5.0)
    cylinder_source.SetHeight(20.0)
    cylinder_source.SetResolution(16)
    cylinder_source.Update()

    # Task 2 - Elevation Filter
    elevation_filter = vtk.vtkElevationFilter()
    elevation_filter.SetInputConnection(cylinder_source.GetOutputPort())
    elevation_filter.SetLowPoint(0, -10, 0)
    elevation_filter.SetHighPoint(0, 10, 0)
    elevation_filter.Update()

    # Task 3 - Multiple Contours using vtkContourFilter
    contour_filter = vtk.vtkContourFilter()
    contour_filter.SetInputConnection(elevation_filter.GetOutputPort())
    contour_filter.GenerateValues(20, 0.4, 0.5)

    cylinder_mapper = vtk.vtkPolyDataMapper()
    cylinder_mapper.SetInputConnection(contour_filter.GetOutputPort())
    cylinder_mapper.SetScalarRange(elevation_filter.GetOutput().GetScalarRange())

    cylinder_actor = vtk.vtkActor()
    cylinder_actor.SetMapper(cylinder_mapper)

    cylinder_actor.RotateX(0.0)
    cylinder_actor.RotateY(0.0)

    ren = vtk.vtkRenderer()
    ren_win = vtk.vtkRenderWindow()
    ren_win.AddRenderer(ren)
    iren = vtk.vtkRenderWindowInteractor()
    iren.SetRenderWindow(ren_win)

    ren.AddActor(cylinder_actor)
    ren.SetBackground(colors.GetColor3d("BackGroundColor"))
    ren_win.SetSize(1028, 800)
    ren_win.SetWindowName('SCIVIS EX1')

    # This allows the interactor to initalize itself. It has to be
    # called before an event loop.
    iren.Initialize()

    # We'll zoom in a little by accessing the camera and invoking a "Zoom"
    # method on it.
    ren.ResetCamera()
    ren.GetActiveCamera().Zoom(1.0)
    ren_win.Render()

    # Start the event loop.
    iren.Start()

    # TODO Task 4 - Export your Results
    append_filter = vtk.vtkAppendFilter()
    append_filter.AddInputConnection(contour_filter.GetOutputPort())
    append_filter.Update()

    writer = vtk.vtkXMLUnstructuredGridWriter()
    writer.SetFileName("contour.vtu")
    writer.SetInputConnection(append_filter.GetOutputPort())
    writer.SetDataModeToAscii()
    writer.Write()


if __name__ == '__main__':
    main()
