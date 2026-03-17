#!/usr/bin/env python

import vtk
import numpy as np

def main():
    mountain =(
        [
            [0, 0.2, 0, 0 ,0],
            [0.1, 1, 0.1, 0, 0],
            [0, 0.2, 0]
        ])
    colors = vtk.vtkNamedColors()
    # Create points on an XY grid with random Z coordinate
    points = vtk.vtkPoints()
    rng = vtk.vtkMinimalStandardRandomSequence()
    rng.SetSeed(8775586)  # For testing.
    for x in range(0, 5):
        for y in range(0, 5):
            #rValue = mountain[x][y]
            if x==2 and y==2:
                rValue=2
            else:
                rValue = rng.GetValue()
            rng.Next()
            points.InsertNextPoint(x, y, rValue)

    # Add the grid points to a polydata object
    polydata = vtk.vtkPolyData()
    polydata.SetPoints(points)

    # visualize the points
    glyphFilter = vtk.vtkVertexGlyphFilter()
    glyphFilter.SetInputData(polydata)
    glyphFilter.Update()

    # Create a mapper and actor
    pointsMapper = vtk.vtkPolyDataMapper()
    pointsMapper.SetInputConnection(glyphFilter.GetOutputPort())

    pointsActor = vtk.vtkActor()
    pointsActor.SetMapper(pointsMapper)
    pointsActor.GetProperty().SetPointSize(3)
    pointsActor.GetProperty().SetColor(colors.GetColor3d("Red"))

    # Triangulate the grid points
    delaunay = vtk.vtkDelaunay2D()
    delaunay.SetInputData(polydata)
    delaunay.Update()

    elevation = vtk.vtkElevationFilter()
    elevation.SetInputConnection(delaunay.GetOutputPort())
    elevation.SetLowPoint(0.0, 0, 0)
    elevation.SetHighPoint(0.0, 0.0, 1.0)
    elevation.Update()

    # Create a mapper and actor
    triangulatedMapper = vtk.vtkPolyDataMapper()
    triangulatedMapper.SetInputConnection(elevation.GetOutputPort())

    triangulatedActor = vtk.vtkActor()
    triangulatedActor.SetMapper(triangulatedMapper)

    # Create a renderer, render window, and interactor
    renderer = vtk.vtkRenderer()
    renderWindow = vtk.vtkRenderWindow()
    renderWindow.AddRenderer(renderer)
    renderWindowInteractor = vtk.vtkRenderWindowInteractor()
    renderWindowInteractor.SetRenderWindow(renderWindow)

    # Add the actor to the scene
    renderer.AddActor(pointsActor)
    renderer.AddActor(triangulatedActor)
    renderer.SetBackground(colors.GetColor3d("Green"))  # Background color green

    # Render and interact
    renderWindow.Render()
    renderWindowInteractor.Start()

    writer = vtk.vtkPolyDataWriter()
    writer.SetFileName("test.vtk")
    writer.SetInputConnection(elevation.GetOutputPort())
    writer.Write()

if __name__ == '__main__':
    main()
