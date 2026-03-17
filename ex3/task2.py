import vtk



is_pre_classification = False  # start in post-classification mode

def toggle_classification(obj, event):
    global is_pre_classification, mapper, render_window
    if is_pre_classification:
        mapper.SetInterpolateScalarsBeforeMapping(True)   # post-classification
        print("Switched to Post-Classification")
    else:
        mapper.SetInterpolateScalarsBeforeMapping(False)  # pre-classification
        print("Switched to Pre-Classification")
    is_pre_classification = not is_pre_classification
    render_window.Render()

def main():
    global mapper, render_window

    colors = vtk.vtkNamedColors()

    file_name = "prepost.vtk"

    # Read the source file.
    reader = vtk.vtkStructuredPointsReader()
    reader.SetFileName(file_name)
    reader.Update()  # Needed because of GetScalarRange
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    # Create lookup table
    lut = vtk.vtkLookupTable()

    # Create the mapper that corresponds the objects of the vtk.vtk file
    # into graphics elements
    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputData(output)
    mapper.SetLookupTable(lut)
    mapper.SetInterpolateScalarsBeforeMapping(True)  # start post-classification
    mapper.SetScalarRange(scalar_range)
    mapper.SetColorModeToMapScalars()
    mapper.ScalarVisibilityOn()

    # set values of the lookup table
    lut.SetNumberOfColors(256)
    lut.SetHueRange(0.0, 0.667)
    lut.Build()

    # Create the Actor
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.GetProperty().EdgeVisibilityOn()
    actor.GetProperty().SetLineWidth(2.0)
    actor.RotateX(180)

    # Create the Renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.SetBackground(colors.GetColor3d("BackGroundColor"))

    # Create the RendererWindow
    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)
    render_window.SetSize(1028, 800)

    # Create the RendererWindowInteractor and display the vtk_file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)

    def keypress_callback(obj, event):
        key = obj.GetKeySym()
        if key.lower() == 'r':
            toggle_classification(obj, event)

    interactor.AddObserver("KeyPressEvent", keypress_callback)

    interactor.Initialize()
    render_window.SetWindowName('SCIVIS EX3')
    render_window.Render()
    interactor.Start()


if __name__ == '__main__':
    main()
