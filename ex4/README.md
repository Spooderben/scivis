# Assignment 4: Stripped to the Bone

Previous homeworks considered 2D examples. In this assignment we will enter the third dimension! We will work with a CT scan of a skull found in  ```vfhead-ct-small.vti```. We will encounter some of the problems frequently seen when working with 3D data on 2D screens.

## Task 1: Contouring (1P)

Run the provided script ```ReadImageData.py```. You will see that the whole model is rendered as one cube where only the outside surfaces are visible and differently colored:

<img src="img/blocky.png" width="300">. 

This makes it impossible to see any detail and this requires the use of mitigation techniques. Three of these techniques are Contour Lines / Surfaces, Clipping or Volume Rendering. This assignment will cover Contour Surfaces and Clipping, while Volume Rendering will be the focus of a future assignment.

Your first task is to implement a static contour filter. You should know by now how the pipeline works and where the filter has to be inserted. Note that you should assign the contour value based on the scalar range of the read file.
The result should look something like this:

<img src="img/skull.png" width="300">. 


**Summary of your Tasks:** Insert a contour filter into the pipeline. Assign its value based on the dataset. Save your submission code as `task1.py`.

## Task 2: Interactive Contours (2P)
Frequently, one static contour surface is not sufficient to see all details in the data. Therefore, we would like to change the contour value interactively, with the surface updating accordingly.
One simple way to do this is to add a ```vtkSliderWidget``` with corresponding representations and callbacks. In the previous assignment you should have already worked a bit with callbacks and should know that we have to add an observer to our widget, for it to register changes.
Your widget should also get its minimum and maximum values from the dataset. One implementation could look like this:

<img src="img/contourvalue.gif" width="300">. 


**Summary of your Tasks:** Add a slider which changes the contour value and the corresponding surface interactively. Save your code as `task2.py`.


## Task 3: Clipping (2P)
Contour surfaces can overlap each other such that detail on the inside is lost. This is called *occlusion*. A simple way to address this is to add a so-called *clipping plane* in Z-direction (up/down), i.e. to remove all graphical output on one side of the plane.
This can be achieved with a ```vtkClipPolyData``` filter. This filter relies on an implicit function called ```vtkPlane```. Therefore, create a plane in Z-direction and use the vtkClipPolyData filter with this plane.
Add another slider with sensible values to control this clipping. Where can you find these values and what do you have to pay attention to?

The result should look like this:

<img src="img/zClip.gif" width="300">. 


**Summary of Tasks:** Add another slider which controls a ```vtkClipPolyData``` filter in Z-dimension. What is the extent of this dimension and what is the maximum value of the clipping plane? Save your submission code as `task3.py`.
