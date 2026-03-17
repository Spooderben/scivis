import vtk


def main():
    colors = vtk.vtkNamedColors()
    color_bg = map(lambda x: x / 255.0, [255,255, 255, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    file_name = 'elevation.vtk'

    # Read the source file.
    reader = vtk.vtkPolyDataReader()
    reader.SetFileName(file_name)
    reader.Update()
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    # Create the mapper that creates graphics elements
    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputConnection(reader.GetOutputPort())
    mapper.SetScalarRange(scalar_range)

    # Create the Actor
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.GetProperty().SetColor(colors.GetColor3d("DarkSalmon"))
    actor.RotateX(-45)

    # Create the Renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.ResetCamera()
    renderer.SetBackground(colors.GetColor3d("Silver"))

    # Create the RendererWindow
    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)

    # Create the RendererWindowInteractor and display the vti file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)

    # Create Reeb graph filter
    reeb_graph_filter = vtk.vtkPolyDataToReebGraphFilter()
    reeb_graph_filter.SetInputConnection(reader.GetOutputPort())
    reeb_graph_filter.Update()
    
    # Create graph layout view
    graph_view = vtk.vtkGraphLayoutView()
    graph_view.SetRepresentationFromInput(reeb_graph_filter.GetOutput())
    
    # Show the graph in a separate window
    graph_view.GetRenderWindow().SetSize(600, 600)
    graph_view.ResetCamera()
    graph_view.Render()
    
    # Start both visualizations
    interactor.Initialize()
    interactor.Start()


if __name__ == '__main__':
    main()