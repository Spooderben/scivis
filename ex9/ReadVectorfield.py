import vtk


def main():
    colors = vtk.vtkNamedColors()
    color_bg = map(lambda x: x / 255.0, [255,255, 255, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    # file_name = 'task1.vtk'
    file_name = 'vector.vtk'


    # Read the source file.
    reader = vtk.vtkStructuredPointsReader()
    reader.SetFileName(file_name)
    reader.Update()  # Needed because of GetScalarRange
    output = reader.GetOutput()
    output.GetPointData().SetActiveVectors("flow")

    lu = vtk.vtkLookupTable()
    lu.SetNumberOfTableValues(3)
    lu.SetHueRange(0.6667, 0)
    lu.SetTableRange(0, 1)
    lu.Build()
    lu.SetVectorMode(0)


    # mapper + actor for vectorfield
    # Create the mapper that creates graphics elements
    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputConnection(reader.GetOutputPort())
    mapper.SetLookupTable(lu)
    mapper.SetInterpolateScalarsBeforeMapping(True)
    mapper.ScalarVisibilityOn()
    mapper.SetScalarModeToUsePointFieldData()
    mapper.SelectColorArray("flow")
    mapper.SetUseLookupTableScalarRange(True)

    # Create the Actor
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    # show the edges of the image grid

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
