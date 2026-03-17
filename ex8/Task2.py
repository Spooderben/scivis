import vtk
import topologytoolkit as ttk


def main():
    colors = vtk.vtkNamedColors()
    file_name = 'elevation.vtk'

    # Read the source file
    reader = vtk.vtkPolyDataReader()
    reader.SetFileName(file_name)
    reader.Update()
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    # Create the mapper and actor for the original dataset
    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputConnection(reader.GetOutputPort())
    mapper.SetScalarRange(scalar_range)

    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.RotateX(-45)
    actor.GetProperty().SetOpacity(0.8)

    # Create TTK contour tree
    contour_tree = ttk.ttkContourTree()
    contour_tree.SetInputConnection(reader.GetOutputPort())
    contour_tree.SetInputArrayToProcess(0, 0, 0, 0, "Elevation")
    contour_tree.Update()
    
    # Create mapper and actor for the contour tree
    tree_mapper = vtk.vtkDataSetMapper()
    tree_mapper.SetInputData(contour_tree.GetOutput(0))
    
    tree_actor = vtk.vtkActor()
    tree_actor.SetMapper(tree_mapper)
    tree_actor.GetProperty().SetColor(0, 0, 0)  # Black
    tree_actor.GetProperty().SetLineWidth(2)
    tree_actor.GetProperty().SetRepresentationToWireframe()

    # Create renderer and window
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.AddActor(tree_actor)
    renderer.ResetCamera()
    renderer.SetBackground(colors.GetColor3d("Silver"))

    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)
    render_window.SetSize(800, 600)

    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)
    interactor.Initialize()
    interactor.Start()


if __name__ == '__main__':
    main()