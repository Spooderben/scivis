import vtk

def main():
    colors = vtk.vtkNamedColors()
    colors.SetColor("BackGroundColor", 1.0, 1.0, 1.0)

    file_name = 'elevation_small.vti'

    # Read the image data
    reader = vtk.vtkXMLImageDataReader()
    reader.SetFileName(file_name)
    reader.Update()
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    # Create the mapper
    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputConnection(reader.GetOutputPort())
    mapper.SetScalarRange(scalar_range)

    # Setup a custom lookup table
    lut = vtk.vtkLookupTable()
    lut.SetNumberOfTableValues(256)
    lut.Build()

    for i in range(256):
        t = i / 255.0
        if t < 0.2:
            lut.SetTableValue(i, 0.0, 0.2, 0.8, 1.0)  # ocean blue
        elif t < 0.3:
            lut.SetTableValue(i, 0.9, 0.85, 0.6, 1.0)  # sand
        elif t < 0.5:
            lut.SetTableValue(i, 0.1, 0.8, 0.1, 1.0)   # green
        elif t < 0.7:
            lut.SetTableValue(i, 0.0, 0.5, 0.0, 1.0)   # dark green
        elif t < 0.9:
            lut.SetTableValue(i, 0.6, 0.4, 0.2, 1.0)   # brown
        else:
            lut.SetTableValue(i, 1.0, 1.0, 1.0, 1.0)   # snow

    mapper.SetLookupTable(lut)

    # Create the actor
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.RotateX(180)

    # Create the renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.ResetCamera()
    renderer.SetBackground(colors.GetColor3d("BackGroundColor"))

    # Create the render window
    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)

    # Create the interactor
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)

    # Show
    interactor.Initialize()
    render_window.Render()
    interactor.Start()

if __name__ == '__main__':
    main()
