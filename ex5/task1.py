import vtk

# Edge list: corresponds to corners.png (Edge indices: 0–5)
edges = [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)]

# Case table mapping from case index (binary of corner test) to list of triangle edge indices
case_to_edges = {
    1: [[0, 2, 3]],
    2: [[0, 1, 4]],
    3: [[1, 2, 4], [2, 3, 4]],
    4: [[1, 2, 5]],
    5: [[0, 3, 5], [0, 5, 1]],
    6: [[0, 2, 5], [0, 5, 4]],
    7: [[3, 4, 5]],
    8: [[3, 4, 5]],
    9: [[0, 2, 5], [0, 5, 4]],
    10: [[0, 3, 5], [0, 5, 1]],
    11: [[1, 2, 5]],
    12: [[1, 2, 4], [2, 3, 4]],
    13: [[0, 1, 4]],
    14: [[0, 2, 3]],
}

def interpolate(p1, p2, v1, v2, v_known):
    # Linear interpolation between two 3D points
    if v1 == v2:
        return p1 
    t = (v_known - v1) / (v2 - v1)
    return [p1[i] + t * (p2[i] - p1[i]) for i in range(3)]

def mt(id_l, scalars, points, value):
    result_poly_data = vtk.vtkPolyData()
    result_points = vtk.vtkPoints()
    result_cells = vtk.vtkCellArray()

    point_coords = []
    point_vals = []
    case_num = 0

    # Store coordinates and scalar values
    for i in range(id_l.GetNumberOfIds()):
        point_id = id_l.GetId(i)
        coord = points.GetPoint(point_id)
        val = scalars.GetComponent(point_id, 0)
        point_coords.append(coord)
        point_vals.append(val)
        if val > value:
            case_num |= (1 << i)

    # No contour in this tetrahedron
    if case_num == 0 or case_num == 15:
        return result_poly_data

    edge_points = {}
    # Compute interpolated points on each edge if needed
    for e_idx, (i, j) in enumerate(edges):
        vi, vj = point_vals[i], point_vals[j]
        if (vi < value and vj >= value) or (vj < value and vi >= value):
            pi, pj = point_coords[i], point_coords[j]
            edge_points[e_idx] = interpolate(pi, pj, vi, vj, value)

    # Build triangle(s)
    for triangle in case_to_edges.get(case_num, []):
        polygon = vtk.vtkPolygon()
        polygon.GetPointIds().SetNumberOfIds(3)
        for k, edge_idx in enumerate(triangle):
            pt = edge_points[edge_idx]
            pid = result_points.InsertNextPoint(pt)
            polygon.GetPointIds().SetId(k, pid)
        result_cells.InsertNextCell(polygon)

    result_poly_data.SetPoints(result_points)
    result_poly_data.SetPolys(result_cells)
    return result_poly_data

def main():
    colors = vtk.vtkNamedColors()
    color_bg = map(lambda x: x / 255.0, [255, 255, 255, 255])
    colors.SetColor("BackGroundColor", *color_bg)

    file_name = 'tetra.vtk'

    # Read the source file.
    reader = vtk.vtkUnstructuredGridReader()
    reader.SetFileName(file_name)
    reader.Update()
    output = reader.GetOutput()
    scalar_range = output.GetScalarRange()

    poly_data_append_filter = vtk.vtkAppendPolyData()
    id_l = vtk.vtkIdList()
    nr_of_cells = output.GetNumberOfCells()
    scalars = output.GetPointData().GetScalars()
    points = output.GetPoints()

    # Adjust the contour value here
    contour_value = 3.5

    for i in range(nr_of_cells):
        output.GetCellPoints(i, id_l)
        current = mt(id_l, scalars, points, contour_value)
        poly_data_append_filter.AddInputData(current)
    poly_data_append_filter.Update()

    # Visualize the result
    contour_mapper = vtk.vtkPolyDataMapper()
    contour_mapper.SetInputData(poly_data_append_filter.GetOutput())

    contour_actor = vtk.vtkActor()
    contour_actor.SetMapper(contour_mapper)
    contour_actor.GetProperty().SetColor(1.0, 0.0, 0.0)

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

    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.AddActor(contour_actor)
    renderer.AddActor(axes)
    renderer.ResetCamera()
    renderer.SetBackground(colors.GetColor3d("Silver"))

    renderer_window = vtk.vtkRenderWindow()
    renderer_window.SetSize((800, 600))
    renderer_window.AddRenderer(renderer)

    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(renderer_window)

    interactor.Initialize()
    interactor.Start()

if __name__ == '__main__':
    main()
