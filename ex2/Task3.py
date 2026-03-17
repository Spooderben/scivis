import vtk


def main():
    colors = vtk.vtkNamedColors()

    file_name = "suzanne.obj"

    # Read the source file.
    reader = vtk.vtkOBJReader()
    reader.SetFileName(file_name)
    reader.Update()
    output = reader.GetOutput()

    # Create the Outline Filter
    outline = vtk.vtkOutlineFilter()
    outline.SetInputData(output)
    # Change default filter to faces
    outline.GenerateFacesOn()


    # Create the Outline Mapper
    outline_mapper = vtk.vtkPolyDataMapper()
    outline_mapper.SetInputConnection(outline.GetOutputPort())


    # Create the Outline Actor
    outline_actor = vtk.vtkActor()
    outline_actor.SetMapper(outline_mapper)
    outline_actor.GetProperty().SetOpacity(0.3)
    outline_actor.GetProperty().SetColor(colors.GetColor3d("White"))

    # Create the Wireframe Mapper
    wireframe_mapper = vtk.vtkDataSetMapper()
    wireframe_mapper.SetInputData(output)

    # Create the Wireframe Actor
    wireframe_actor = vtk.vtkActor()
    wireframe_actor.SetMapper(wireframe_mapper)
    # Set wireframe rendering mode
    wireframe_actor.GetProperty().SetRepresentationToWireframe()
    wireframe_actor.GetProperty().SetColor(colors.GetColor3d("UltraMarine"))

    # Create the Renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(wireframe_actor)
    renderer.AddActor(outline_actor)
    renderer.SetBackground(colors.GetColor3d("BackGroundColor"))

    # Create the RendererWindow
    renderer_window = vtk.vtkRenderWindow()
    renderer_window.AddRenderer(renderer)
    renderer_window.SetSize(1028, 800)

    # Create the RendererWindowInteractor and display the vtk_file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(renderer_window)
    interactor.Initialize()
    renderer_window.SetWindowName('SCIVIS EX2')
    interactor.Start()


if __name__ == '__main__':
    main()

