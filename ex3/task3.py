import vtk

def main():
    # Start pipeline with reader
    reader = vtk.vtkUnstructuredGridReader()
    reader.SetFileName('scattered.vtk')
    reader.Update()
    
    # Extract points from unstructured grid
    unstructured_grid = reader.GetOutput()
    points = unstructured_grid.GetPoints()
    
    input_data = vtk.vtkPolyData()
    input_data.SetPoints(points)
    
    verts = vtk.vtkCellArray()
    for i in range(points.GetNumberOfPoints()):
        verts.InsertNextCell(1)
        verts.InsertCellPoint(i)
    input_data.SetVerts(verts)
    
    # Add Delaunay filter to pipeline
    delaunay = vtk.vtkDelaunay2D()
    delaunay.SetInputData(input_data)
    delaunay.Update()
    
    # Add scalar values to points for gradient coloring
    delaunay_output = delaunay.GetOutput()
    n_points = delaunay_output.GetNumberOfPoints()
    
    point_scalars = vtk.vtkFloatArray()
    point_scalars.SetNumberOfTuples(n_points)
    
    for i in range(n_points):
        point = delaunay_output.GetPoint(i)
        scalar_value = point[0] + point[1]
        point_scalars.SetValue(i, scalar_value)
    
    delaunay_output.GetPointData().SetScalars(point_scalars)
    
    # Extract edges from triangulation
    edge_filter = vtk.vtkExtractEdges()
    edge_filter.SetInputData(delaunay_output)
    edge_filter.Update()
    
    # Create mapper and actor for triangulation lines
    triangulation_mapper = vtk.vtkPolyDataMapper()
    triangulation_mapper.SetInputConnection(edge_filter.GetOutputPort())
    triangulation_mapper.SetScalarModeToUsePointData()
    
    lut = vtk.vtkLookupTable()
    lut.SetHueRange(0.0, 0.8)
    lut.SetSaturationRange(1.0, 1.0)
    lut.SetValueRange(1.0, 1.0)
    lut.Build()
    triangulation_mapper.SetLookupTable(lut)
    
    triangulation_actor = vtk.vtkActor()
    triangulation_actor.SetMapper(triangulation_mapper)
    triangulation_actor.GetProperty().SetLineWidth(3)
    
    # Create mapper and actor for points
    points_mapper = vtk.vtkPolyDataMapper()
    points_mapper.SetInputData(input_data)
    
    points_actor = vtk.vtkActor()
    points_actor.SetMapper(points_mapper)
    points_actor.GetProperty().SetPointSize(8)
    points_actor.GetProperty().SetColor(1.0, 0.0, 0.0)
    points_actor.GetProperty().SetRepresentationToPoints()
    
    # Create renderer
    renderer = vtk.vtkRenderer()
    renderer.AddActor(triangulation_actor)
    renderer.AddActor(points_actor)
    renderer.SetBackground(0.8, 0.8, 0.8)
    
    # Create render window
    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)
    render_window.SetSize(800, 600)
    
    # Create interactor
    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)
    
    render_window.Render()
    interactor.Start()

if __name__ == "__main__":
    main()