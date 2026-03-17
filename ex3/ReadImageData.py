import vtk


def main():
    colors = vtk.vtkNamedColors()
    color_bg = map(lambda x: x / 255.0, [255,255, 255, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    # file_name = 'task1.vtk'
    file_name = 'elevation_small.vti'


    # Read the source file.
    reader = vtk.vtkXMLImageDataReader()
    reader.SetFileName(file_name)
    reader.Update()  # Needed because of GetScalarRange
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()


    # Create the mapper that creates graphics elements
    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputConnection(reader.GetOutputPort())
    mapper.SetScalarRange(scalar_range)

    lut = vtk.vtkLookupTable()
    lut.SetNumberOfColors(2)
    lut.SetTableValue(0, (1, 0, 0, 1))
    lut.SetTableValue(1, (1, 1, 1, 1))

    mapper.SetLookupTable(lut)

    # Create the Actor
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    # show the edges of the image grid
    actor.GetProperty().SetColor(colors.GetColor3d("DarkSalmon"))
    actor.RotateX(180)

    # Create the Renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.ResetCamera()
    renderer.SetBackground(colors.GetColor3d("Silver"))

    # Create the RendererWindow
    renderer_window = vtk.vtkRenderWindow()
    renderer_window.AddRenderer(renderer)

    # Create the RendererWindowInteractor and display the vti file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(renderer_window)
    interactor.Initialize()
    interactor.Start()



if __name__ == '__main__':
    main()
