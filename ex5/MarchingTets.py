import vtk


def interpolate(p1, p2, v1, v2, v_known):
    # TODO implement linear interpolation. May be useful.
    return 0


def mt(id_l, scalars, points, value):
    result_poly_data = vtk.vtkPolyData()
    result_points = vtk.vtkPoints()
    case_num = 0
    point_coords = []
    point_vals = []
    # this loops over the points in the current cell and saves their coords and vals in their variables
    for i in range(id_l.GetNumberOfIds()):
        point_id = id_l.GetId(i)
        point_coords.append(points.GetPoint(point_id))
        point_vals.append(scalars.GetComponent(point_id, 0))

    # TODO check cases, fill polydata

    return result_poly_data


def main():
    colors = vtk.vtkNamedColors()
    color_bg = map(lambda x: x / 255.0, [255, 255, 255, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    file_name = 'tetra.vtk'

    # Read the source file.
    reader = vtk.vtkUnstructuredGridReader()
    reader.SetFileName(file_name)
    reader.Update()  # Needed because of GetScalarRange
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    # Task 2: Triangulate the input

    poly_data_append_filter = vtk.vtkAppendPolyData()
    id_l = vtk.vtkIdList()
    nr_of_cells = output.GetNumberOfCells()
    scalars = output.GetPointData().GetScalars()
    points = output.GetPoints()
    for i in range(nr_of_cells):
        output.GetCellPoints(i, id_l)
        current = mt(id_l, scalars, points, 3.5)
        poly_data_append_filter.AddInputData(current)
    poly_data_append_filter.Update()
    
    # Task 3: compare it to the vtk ContourFilter

    contour_mapper = vtk.vtkPolyDataMapper()
    contour_mapper.SetInputData(poly_data_append_filter.GetOutput())

    contour_actor = vtk.vtkActor()
    contour_actor.SetMapper(contour_mapper)

    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputConnection(reader.GetOutputPort())
    mapper.SetScalarRange(scalar_range)
    mapper.SetInterpolateScalarsBeforeMapping(True)

    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.GetProperty().SetRepresentationToWireframe()
    actor.GetProperty().SetLineWidth(2.0)
    actor.GetProperty().SetOpacity(0.3)

    axes = vtk.vtkAxesActor()

    # Create the Renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.AddActor(contour_actor)
    renderer.AddActor(axes)
    renderer.ResetCamera()
    renderer.SetBackground(colors.GetColor3d("Silver"))

    # Create the RendererWindow
    renderer_window = vtk.vtkRenderWindow()
    renderer_window.SetSize((800, 600))
    renderer_window.AddRenderer(renderer)

    # Create the RendererWindowInteractor and display the vti file
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(renderer_window)

    interactor.Initialize()
    interactor.Start()


if __name__ == '__main__':
    main()
