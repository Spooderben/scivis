import vtk
import argparse

def main(file_name):
    colors = vtk.vtkNamedColors()
    color_bg = map(lambda x: x / 255.0, [13, 3, 7, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    # Read the source file.
    reader = vtk.vtkUnstructuredGridReader()
    reader.SetFileName(file_name)
    reader.Update()  # Needed because of GetScalarRange
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    # Create the mapper that corresponds the objects of the vtk.vtk file
    # into graphics elements
    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputData(output)
    mapper.SetScalarRange(scalar_range)

    # Create the Actor
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.GetProperty().EdgeVisibilityOn()
    actor.GetProperty().SetLineWidth(2.0)

    # Create the Renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.SetBackground(colors.GetColor3d("BackGroundColor"))

    # Create the RendererWindow
    renderer_window = vtk.vtkRenderWindow()
    renderer_window.AddRenderer(renderer)
    renderer_window.SetSize(1028, 800)

    # Create the RendererWindowInteractor and display the vtk_file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(renderer_window)
    interactor.Initialize()
    renderer_window.SetWindowName(".vtu Reader - {}".format(file_name))
    interactor.Start()


if __name__ == '__main__':

    parser = argparse.ArgumentParser(description='Process a path to a vtk file.')
    parser.add_argument('path', type=str,
                        help='The path to the unstructured grid')

    args = parser.parse_args()
    main(args.path)
