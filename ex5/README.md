# Assignment 5: Marching through Space
In the previous assignments, we have seen multiple ways to visualize three-dimensional scalar data. One very prominent of these methods is contouring, showing only the surfaces with the specified contour value.

As of now, we only used built-in VTK filters to do this. For this assignment, we will implement our own contouring method, prepare a dataset such that our method works with it, and compare it with the vtk filter.

For this assignment, you should have watched the video on Chapter 4.

## Task 1: Marching Tetrahedra (3P)
In the lecture, you have learned about Marching Squares and Marching Cubes to compute contour lines / surfaces. In this task, we want to implement a very similar method which has some advantages, but also some disadvantages: Marching Tetrahedra.

This algorithm was first developed because Marching Cubes was patented for a long time, and it also clarifies a minor ambiguity problem of Marching Cubes. But of course, the dataset has to be specially prepared for the tetrahedral traversal to work. We will look at this in Task 2, for the beginning we work with a simplified dataset.

For the beginning, our dataset is very simplified: it contains only one tetrahedron. However, this makes it easier for us to understand what is happening and to debug our inital code.

Start by running the provided ```MarchingTets.py```. You should see the following:

<img src="img/tetra.png" width="300">. 

The basic functionality of it exists already, everything you need to modify for Task 1 are the methods `mt(id_l, scalars, points, value)` and `interpolate(p1, p2, v1, v2, v_known)`. To change the contour value, change the *value* attribute when calling `mt(...)`.

The pipeline starts by reading the file with an UnstructuredGrid reader. We then extract a number of necessary attributes from this data (e.g. the number of cells, the points etc). We then loop over all the cells (the **marching** part), with each cell needing to be a **tetrahedron**.
In the method `mt(..)`, you are also given some basic functionality to make working with the VTK classes easier for you. You do not need to completely understand the first loop, you should know that the `point_coords` and `point_vals` arrays contain the coordinates and values of all the points belonging to the current cell.


Now you need to check for different cases. These cases can be roughly ordered in 3 ways:
1) all point values are above / below the contour value
2) exactly one point is below / above, while all other points are above / below
3) two points are above the contour value, two points are below it

For these cases, it will probably be easiest to compute a case table depending on the binary representation of the corners (0 = the value at the corner is below the contour value, 1 = the value at the corner is below the contour value). For the sake of uniformity, please use the following corner- / edge-ordering:

<img src="img/corners.png" width="300">. 


Check for each cell to which of these cases it belongs (and which points are above / below the value). Find out with which edges the contour intersects and where the intersection point lies (*hint*: this is where `interpolate(..)` should be used).

We expect `mt(..)` to return a vtkPolyData object with a vtkPolygon and vtkPoints inside it. These polydata objects are combined into one contour surface by the vtkAppendPolyData filter we constructed outside of the loop. To see how to create vtkPolyData, see [these](https://vtk.org/Wiki/VTK/Tutorials/GeometryTopology) examples. Even though they are written in C++, the knowledge learned there is easily transfered to Python by mostly changing `object->DoSomething()` to `object.DoSomeThing()` and changing how objects are created.
Each cell has one 2D part of the contour surface, therefore you need to look at the Geometry + Polygon example.

Play a bit with the contour value and the data values of the tetrahedron. The result should look something like this (value=3.5):

<img src="img/contour.png" width="300">. 

**Summary of Tasks:** Design and implement a Marching Tetrahedra algorithm. For each cell, return one vtkPolyData object, containing the part of the contour in this cell. Your submission file, `task1.py`, should render the tetrahedron and the contour as shown in the image above.


## Task 2: Triangulation (1P)

If you want to use your Marching Tetrahedra algorithm for your contour surfaces, the cells of your input data must be Tetrahedra. But for most of the datasets you found in the real world this might be not the case. Therefore, you need to generate a triangulation of the input data.
In Exercise 3 Task 3 you have used Delaunay2D for generating a triangulation of a plane. Your task now is to use the equivalent procedure for 3D. For testing you can use the file cube.vtk.

The triangulated cube.VTK file should look like:

<img src="img/triang.jpg" width="300">. 


The result for a contour value of 0.7 should look like:

<img src="img/triang_contour.jpg" width="300">. 


**Summary of Tasks:** Load a vtkUnstructuredGrid and  triangulate it by using a suitable algorithm. Then, apply your Marching Tetrahedra algorithm. Save your submission code as `task2.py`.


## Task 3: Comparing with VTK (1P)

Now that we have our custom Marching Tetrahedrons filter, we can compare it with the implementation that VTK uses to see if we did everything right.
To do this, create a `vtkContourFilter` and add it to your visualization.
You can compare your results with the `sphere.vtk` and the `cube.vtk`. Those examples should look the same, however, this may not always be the case. Why?
*Hint: Check the scalar ranges of the datasets to make sure that your isosurface is in a valid range.*

**Summary of Tasks:** Implement a `vtkContourFilter` and compare it to your own implementation. Why could Marching Tetrahedra and Marching Cubes differ? Put your answer into the designated field below. For the code, save your submission as `task3.py`. Please explain how to do the comparison in comments in your code.
