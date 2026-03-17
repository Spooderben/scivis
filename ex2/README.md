# Assignment 2: Data Representations / Actors 

This assignment is mostly concerned with data representation (chapter 2 in the course) and aims at studying how to work with grids, points, cells and variables stored in them. To succesfully complete this assignment, you should have watched at least the first hour of the Data & Representation video.

## Task 1: Regular Grid: A Canvas for your Creativity (1P)

In the course, you learned about different grid types. The simplest form is the *regular grid* in which one only has to specify an origin point, dimensions, and a spacing, and the grid will be built uniformly.
As discussed in the course (slides 2-35), this is easily implemented in VTK. The skeleton of a regular grid file is presented in `task1.vtk`.
The file starts with the `DataFile version` used, the name of the dataset and whether the data is recorded in ASCII or binary.
The line starting with `DATASET` specifies which dataset type is encoded, in our case a regular grid.
The next three lines contain all of the data for the simple regular grid: the dimensions in each direction, the origin of the grid and the spacing between points in each dimension. (A comprehensive overview over all the different file and data types VTK supports can be found [here](https://vtk.org/wp-content/uploads/2015/04/file-formats.pdf).)

To do visualization, it is necessary to associate data / attribures with this grid. These can be encoded via POINT_DATA (associated per point) or CELL_DATA (associated per cell). This data will be interpreted using a lookup table / colormap. Our example is a simple grayscale colormap going from white to black.

Running the script `ReadStructuredPoints.py` as provided, you will receive an error because the file is incomplete: it is specified that data is given for all 36 points (because we have created a grid of 6x6x1 points), but in the file, it actually is not. 

Your task is to fix this by adding the scalar values to draw something on the canvas. Try to understand the ordering of values, and maybe even create a small drawing by setting appropriate values.

**Summary  of Tasks:** Change the POINT_DATA to create something on the provided "canvas" in `task1.vtk`. Be creative! You are allowed to change the dimensions of the grid.

Note: An interesting line of code is `mapper.SetInterpolateScalarsBeforeMapping(False)`. Try changing the `False` to `True` and see what changes. We will go more into detail on this phenomenon in the next assignment.

---

## Task 2: Unstructured Grids (2P)

### Example and general Description

This task is aimed at working with the definition of unstructured grids, and in particular their representation in the VTK file format. 
<!-- 
We will first look at the following example, which can be found in task2.vtk: 

```
# vtk DataFile Version 1.0
2D Unstructured Grid for SCI VIS EX
ASCII

DATASET UNSTRUCTURED_GRID
POINTS 8 float
-1.0 -1.0 1.0
1.0  -1.0 1.0
-1.0 1.0  1.0
1.0  1.0  1.0
-1.0 -1.0 -1.0
1.0  -1.0 -1.0
-1.0 1.0  -1.0
1.0  1.0  -1.0

CELL_TYPES 1
11

CELLS 1 9
8  0  1  2  3  4  5  6  7

POINT_DATA 8
SCALARS velocity float
LOOKUP_TABLE default
1.0
2.0
1.0
2.0
1.0
2.0
1.0
2.0
```

This .vtk file describes a cube. We can achieve this by defining 8 point coordinates, which is done with the keyword `POINTS`.
After this keyword, we have to specify the amount of points we want to define.
In this example we want to define 8 points, therefore, we have to set this number to 8. The datatype of the coordinates is defined as `float`.

To create geometry, we need to create cells, which can be different built-in types (the different types available can be found [here](https://vtk.org/wp-content/uploads/2015/04/file-formats.pdf#page=9). Moreover, this PDF explains the legacy of VTK file formats in great detail).

In the example we use the cell type 11, which corresponds to `VTK_VOXEL`. To create such a voxel, we have to specify with the keyword `CELLS` the amount of cells (in our case 1) and how many points this cell consists of.
A `VTK_VOXEL` has 8 points, but we have to specifiy the amount of points per cell. Therefore, we have to write in one line:
numPoints, p_0, p_1, p_2, p_3, ...
When we have specified all this, we get the following valid geometry.
-->

The example unstructured grid provided in `task2.vtk` represents a simple cube, encoded as a `VTK_VOXEL` over eight points. First, using the lecture materials and the [VTK file format documentation](https://vtk.org/wp-content/uploads/2015/04/file-formats.pdf), try to understand what exactly is represented by this file. 

Visualized, it looks like this:

<!-- 
<img src="img/quader_without_scalars.png" width="300">.

Since we want to do *scientific* visualization, we need to understand again how to associate data with the grid. For this, we have different options:
- We could store data as `point`, `cell` or `field` data. 
- Moreover, the datatypes could be `scalars` or `vectors`. 

For now, let's stick to scalars; the course will go into further detail regarding other data types in the following chapters.

In `task2.vtk`, `POINT_DATA` is used to store a scalar attribute `velocity`. (The LOOKUP_TABLE entry can specify a colormap used for visualizing the data; ignore this for now, we will see colormaps in more detail in the next assignment)

After we have specified these data, the cube looks like the following:
-->
<img src="img/quader.png" width="300">.

Note, that scalars are defined for each of the 8 vertices (`POINT_DATA`), and VTK automatically converts these to colors using a color map and interpolates the colors over the cell surfaces.

Your task is to manipulate the text file in such a way the resulting dataset takes the alternative form:

<img src="img/hourglass_without_scalars.png" width="300">.
<img src="img/hourglass.png" width="300" style="float:left; margin-left: 25px">

This can be achieved by changing the description in `task2.vtk`: 
- You may have to add point(s)
- You may have to change the cell type(s)
- You may have to change the number of cells
- You may have to come up with a meaningful ording of the points inside the cell definition, see again [here](https://vtk.org/wp-content/uploads/2015/04/file-formats.pdf).

(It is a safe bet that you cannot use a single VTK_VOXEL cell type for the target dataset.)

To test your experiments, use the provided script by running

``` shell
python ReadUnstructuredGrid.py task2.vtk
```
**Summary of Tasks:** Manipulate the provided unstructured grid file (`task2.vtk`) to create the shown dataset.

---

## Task 3: Working with Actors and Mappers (2P)

In the previous tasks and assignments, we only worked with the basic actors and mappers. As we have seen, mappers *map* data to graphical primitives, while actors are used to represent entities in rendered scenes. Up to now, we have always used only one mapper and one actor.

This task will show you that this is limiting and that it is possible, even desirable, to have multiple actors and mappers, each with different purposes. This illustrates that the VTK pipeline does not actually have to be linear, but can branch out for different object and merge again to show different visualizations at the same time. In other words, it can be an arbitrary graph.

Start by running `ReadObj.py`. You should get a render window showing a monkey head (the Suzanne model from Blender). The code sets up two mappers and two actors. The first mapper is called `wireframe_mapper`, and its corresponding actor take the data and just renders it. The second mapper (`outline_mapper`) currently doesn't do anything.

**Your tasks** 

1. 
   Insert an outline filter ([`vtkOutlineFilter`](https://vtk.org/doc/nightly/html/classvtkOutlineFilter.html), extracts a dataset's bounding box) before the outline mapper and to connect them such that the outline is shown. The default behaviour for the outline filter is to return edges, but this can be changed. Find the corresponding function from the documentation and change the representation to show faces. Now you should see a cube, the dataset's bounding box, hiding the actual dataset.

2. 
   With the solid outline, Suzanne is not visible anymore. The outline should really be rendered semi-transparently, and the actor can be set up correspondingly. All rendering parameters of an actor are encapsulated in a [`vtkProperty`](https://vtk.org/doc/nightly/html/classvtkProperty.html) class, which is accessible using the actor's GetProperty() method. Call the corresponding function (see docs) for transparency on the returned vtkProperty object.

    (The reason this is called a property is mostly of historical nature: in earlier times, OpenGL material properties were simply called "property". This naming is not really used anymore, but VTK still uses class names `vtkProperty` and `vtkOpenGLProperty`.)

3. 
   Explore further rendering modes by making the `wireframe_actor` actually display Suzanne in wireframe mode. This can be achieved by setting up `wireframe_actor`'s property.

You basic result at this point should look like this:

<img src="img/suzanne_basic.png" width="600">.

If you want to, you can create more mappers and actors and play around with the different available properties. An advanced result could look like this:

<img src="img/suzanne.png" width="600">.

**Summary of Tasks:** Add a semi-transparent bounding box around Suzanne, and display Suzanne in wireframe mode. Save your submission code as `task3.py`. Additionally, be creative!
