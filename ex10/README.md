# Assignment 10: Higher Spheres (Bonus)
In this final assignment, we will leave further look at vector fields and briefly touch on tensor fields. For this assignment, you should have watched all the videos. This assignment is a **bonus** assignment, which means that you can use it to get some additional points if it is close, but it is not necessary to submit this assignment to get the qualification.


## Task 1: Timelines (2P)
In the previous assignment we worked on a glyph-based visualization of vector fields and streamlines. There are some other types of field lines which are closely connected to streamlines called streaklines, pathlines and timelines. When the vector field is static, most of these look similar. The only line type with big differences is the timeline. This is why we want to implement them in this assignment.

Timelines are formed by a set of particles seeded on a line. By observing how this line moves throughout the vector field and eventually breaks up, we can deduce many things about the flow of the field.

Start by copying your solution from last week into the `main`-method of `ReadVectorfield.py` and running it. If you have done the last assignment correctly, you should see the colored vector field with streamlines in it. If you had problem with the last assignment or are in any way unable to get a basic script running, contact us.

Given in the script is the method `get_val_at_coord(output, point)`. This method takes the output of the dataset reader and an arbitrary point in the field (not necessarily a data point itself e.g. (0.5, 0.7, 0) would be valid) and returns the interpolated value of the vector field at this point.

Start by seeding points on a line. This can be done in `init_timeline`. Then, either by using threading or by [researching](https://medium.com/@daniel.stjnv/animation-and-callbacks-with-vtk-dd4bd5e55c13) how [animation](https://lorensen.github.io/VTKExamples/site/Python/Utilities/Animation/) in vtk works, you should check the field value for each point in each timestep and move the points according to the vector field (you should probably scale the movement up, otherwise it could be pretty slow).

The result should look somewhat like this:

<img width="500px" src="img/timeline.gif">

**Summary of Tasks:** Create a timeline visualization for this vector field. Save your submission code as `task1.py`.


## Task 2: Going critical... (3P)
A central ingredient in vector field topology are so-called critical points where the vector field vanishes, i. e. a
point x where v(x) = 0.

Considering a dataset described over a regular grid, per cell the vector field is given by the bilinear interpolant

v(r,s) := (1 − s)((1 − r)v i,j + rv i+1,j ) + s((1 − r)v i,j+1 + rv i+1,j+i )),

with local coordinates (r,s). Implement a function that iterates over each cell and determines whether the cell contains a critical point, and
if it does, its location. Display the resulting critical points (e.g. with spheres).

Remark: Solving the above equation for v(r,s) = 0 leads to a system of nonlinear equations. As there is no
general formula for solving such systems, one has to use a numerical approximation such as e.g. [Newton’s
method](https://en.wikipedia.org/wiki/Newton's_method#Nonlinear_systems_of_equations). In our case, you have to compute the vector field [Jacobian matrix](https://en.wikipedia.org/wiki/Jacobian_matrix_and_determinant) ∇ (r,s) in local coordinates. For
each iteration of Newton’s method, solve a linear [2 × 2-system](http://www.mathwords.com/i/inverse_of_a_matrix.htm) (you may use additional libraries e.g. scipy with fsolve is _very_ helpful).
Remember, the critical point is only contained in the cell if 0 ≤ r,s ≤ 1. You may also have to ignore cells
where one of the vertices is zero as well as if the Jacobian matrix has no inverse.
Note: if you are unsure whether you have located all critical points, color mapping on the vector field magnitude may serve as a debugging tool.

*Hint:* The following code may be used to iterate over the cells. After the inner loop, you have the values at the 4 vertices and are free to work with them as you like
``` 
    for i in range(output.GetNumberOfCells()):
        cell = output.GetCell(i)
        ids = cell.GetPointIds()

        values = []
        for i in range(ids.GetNumberOfIds()):
            values.append(output.GetPointData().GetAbstractArray(0).GetTuple(ids.GetId(i)))
```

The result should look like this:

<img width="500px" src="img/critical.png">

**Summary of Tasks:** Calculate and display critical points. Save your submission code as `task2.py`. Why are there so many points in the bottom middle, and how could you remove them?

## Task 3: Tensor Fields (1P)
After scalar fields and vector fields, the next dimension is tensor fields. As you should have learned in the lecture, visualizing tensor fields directly is almost impossible and you need special methods to visualize them in a meaningful way. One of the methods is computing the eigenvalues and using a glyph-based approach.

Luckily for you vtk implements this by itself using the `vtkTensorGlyph` class. Be cautious however, as your glyphs may be much too large! You may need to scale it by a factor of 10e-6 or even less.

The result should look somewhat like this:

<img width="500px" src="img/tensor.png">

**Summary of Tasks:** Modify `Tensors.py` to create a glyph based visualization for the tensor field.
