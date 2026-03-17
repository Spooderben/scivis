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
    contour.SetValue(0, 1337) 

    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputConnection(contour.GetOutputPort())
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

    # Task 3: Slider Z Plane

    interactor.Initialize()
    interactor.Start()


if __name__ == '__main__':
    main()