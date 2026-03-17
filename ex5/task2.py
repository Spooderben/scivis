import vtk
from task1 import mt

def main():
    file_name = "cube.vtk"
    contour_value = 0.7

    # Read file
    reader = vtk.vtkUnstructuredGridReader()
    reader.SetFileName(file_name)
    reader.Update()
    input_data = reader.GetOutput()

    # Triangulate to tetrahedra
    tri_filter = vtk.vtkDataSetTriangleFilter()
    tri_filter.SetInputData(input_data)
    tri_filter.Update()
    tetra_data = tri_filter.GetOutput()

    # Apply marching tetrahedra
    poly_data_append_filter = vtk.vtkAppendPolyData()
    id_list = vtk.vtkIdList()
    scalars = tetra_data.GetPointData().GetScalars()
    points = tetra_data.GetPoints()

    for i in range(tetra_data.GetNumberOfCells()):
        tetra_data.GetCellPoints(i, id_list)
        result = mt(id_list, scalars, points, contour_value)
        poly_data_append_filter.AddInputData(result)
    poly_data_append_filter.Update()

    # Contour visualization
    contour_mapper = vtk.vtkPolyDataMapper()
    contour_mapper.SetInputData(poly_data_append_filter.GetOutput())
    contour_actor = vtk.vtkActor()
    contour_actor.SetMapper(contour_mapper)
    contour_actor.GetProperty().SetColor(1.0, 0.0, 0.0)

    # Wireframe visualization with rainbow colors
    mapper = vtk.vtkDataSetMapper()
    mapper.SetInputData(tetra_data)
    mapper.SetScalarRange(tetra_data.GetScalarRange())
    mapper.SetScalarVisibility(True)
    mapper.SetInterpolateScalarsBeforeMapping(True)
    
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.GetProperty().SetRepresentationToWireframe()
    actor.GetProperty().SetOpacity(0.3)

    # Render
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.AddActor(contour_actor)
    renderer.SetBackground(1.0, 1.0, 1.0)

    render_window = vtk.vtkRenderWindow()
    render_window.SetSize(800, 600)
    render_window.AddRenderer(renderer)

    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)
    interactor.Initialize()
    interactor.Start()

if __name__ == '__main__':
    main()