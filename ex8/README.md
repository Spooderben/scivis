# Assignment 8: Trees are Friends
In this assignment, we will learn how to use a more general method of visualizing scalar data, visualizing the dataset based on its topology. You should have seen the video on chapter 6 for this assignment.

## Task 1: Creating a Contour Tree with vtk (2P)

We have provided you with a dataset containing a small 'mountain range' in `elevation.vtk` and a basic script in `ReebGraph.py`. As of now, this script simply maps and renders the dataset. You task is to create a contour tree and render it in a seperate vtkGraphLayoutView. This class is a subclass of vtkRenderView and works the same as your usual render view.

Your goal now is to create a contour tree to visualize the topology of the dataset. You may realize that there is no direct contour tree class (atleast not in vtk). But there is a vtk class for something more general which you may find if you study the lecture. *Hint: take a close look at the name of the script ;)*

<img src="img/vtk.png" width="600">

**Summary of Tasks:** Create a contour tree visualization for the given dataset. Save your submission code as `task1.py`. Which class do you need to use?

## Task 2: Advanced Topological Methods (1P)

For this task, we will use the topology toolkit, an extension of vtk which is available in anaconda by using `conda install -c conda-forge topologytoolkit`. You can then import it in python the same way as vtk.

We now want to use an advanced class of topological trees called `ttkFTMTree`. Create this tree and connect it to the dataset in the same way as always. You need to set the tree type of this class to type 2 (0: split tree, 1: join tree, 2: contour tree).

We can then create an additional mapper and actor which takes the output of this tree and renders it in the same window as our original dataset. *Caution:* this tree may have multiple outputs, experiment a bit to find out which one you need.

The result should look like this:

<img src="https://i.gyazo.com/9f65ce63818eda7eb28d2f26ccde8a6a.gif" width="400">

Depending on your version of TTK, you might have to manually set the scalar array on which the contour tree is computed (note that vtk grids are allowed to have multiple scalar or vector arrays attached). This is done through the `SetInputArrayToProcess` function, which `ttkFTMTree` inherits from `vtkAlgorithm`. The parameters you need here are `(0,0,0,0,<name of the array>)`. You can find documentation on this method in the vtk documentation of `vtkAlgorithm`.

**Summary of Tasks:** Use TTK to compute the contour tree for the given dataset and render the tree and the original domain together in the same window. Save your submission code as `task2.py`.


## Task 3: Creating Data (1P)

In the previous task, you used a given dataset. Your task now is to create a dataset and observe how the resulting tree changes. For this assignment you need to edit this README file and answer a concrete question.

**Summary of Tasks:** Create an interesting dataset to visualize with a contour tree and submit it as `task3.vtk`. What are problems which can arise when using extreme datasets e.g. all zeros and no elevation? Note that these oddities may even be present in the example data.

*Your answer:* Degenerate cases can make the visualization have holes, rather than creating a coherent surface, as observable with our task3.vtk.
