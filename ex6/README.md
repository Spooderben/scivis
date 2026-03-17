# Assignment 6: Inner Values
In the previous assignments, we have seen multiple ways to visualize three-dimensional scalar data, but only indirect methods which worked by creating visual artifacts (e.g. contours or slices) and rendering them. For this assignment, we want to take a look at **direct volume rendering**, especially using a ray-casting approach, as well as transfer function design.

For this assignment, you should have watched the video on Chapter 5.

## Introduction: Volume Rendering with VTK

Volume Rendering is implemented in various mappers in VTK, the abstract class being vtkVolumeMapper. We use  *vtkSmartVolumeMapper*, a flexible and adaptive mapper which can also make use of the GPU to alleviate the workload.

We start by loading the file and initializing our renderer and render window. We then create our volume mapper and a volume property. 
*vtkVolumeProperty* is used to represent common properties associated with volume rendering, such as properties for determining the type of interpolation to use when sampling a volume, the color of a volume, the scalar opacity of a volume, etc.

The most important properties for us are the color and the scalar opacity. Those are represented through a vtkColorTransferFunction and a vtkPiecewiseFunction respectively. An example how to use these classes is given in the first transfer function. 

## Task 1: Transfer Functions (3P)

Your first task is to implement multiple opacity transfer functions which can be used to highlight different areas.
You are supposed to implement the following transfer functions:
1) CONST (0.5P): assign the same opacity value *opac*, which can be given with the function, to every point. The color should be constant. *Hint: scalar_range may be useful.*
2) STEP (0.5P): assign opacity 0 below a threshold and *opac* above it. The color should be constant.
3) RECT (0.5P): the opacity should by *opac* inside of an interval and 0 outside of it. The color should be linearly interpolated between the two values. You should give two RGB colors to the function.
4) HAT (0.5P): as seen [here](https://en.wikipedia.org/wiki/Triangular_function), opacity should be outside of the interval and *opac* at the center of the interval. Otherwise it should be linearly interpolated. Color should be interpolated as above.
5) BUMP (1P): the BUMP transfer function should use a [*smoothstep*](https://en.wikipedia.org/wiki/Smoothstep) function. Given a smoothness value *N*, the tf should construct a smooth, symmetric opacity profile, peaking at the midpoint between the values. Color should be interpolated as above.

An overview over the different transfer functions can be seen here:

<img src="img/tfs.png" width="500">

The provided code in `VolumeRenderingHead.py` contains test cases (i.e. transfer function calls) that can be selected through by using buttons 1-7. You can use them for testing your implementation as well as initial function calls in the designated part of the main method. We will use the provided test cases to check the correctness of your solution.

**Summary of Tasks:** Implement the 5 transfer functions. Save your code as `task1.py`.

## Task 2: Creating an interesting visualization (1P)
Now that we have our basic transfer functions, we can use them to create meaningful visualizations. Use one or multiple tfs with different values to create such a visualization. One example could look like the following:

<img src="img/head.png" width="500">


**Summary of Tasks:** Create a visualization using transfer functions. Submit your visualization as `task2.py`.
