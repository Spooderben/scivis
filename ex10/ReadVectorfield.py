import vtk


def get_val_at_coord(output, point):
    weights = [0.0, 0.0, 0.0, 0.0]
    outputcell = vtk.vtkPixel()
    idtype = 8
    subid = vtk.reference(0)
    pcoords = [0.0, 0.0, 0.0]
    cell = output.FindAndGetCell(point, outputcell, idtype, 0.001, subid, pcoords, weights)
    if cell is None:
        return 0, 0, 0
    ids = cell.GetPointIds()
    values = []
    for i in range(ids.GetNumberOfIds()):
        values.append(output.GetPointData().GetAbstractArray(0).GetTuple(ids.GetId(i)))

    x_val = weights[0] * values[0][0] + weights[1] * values[1][0] + weights[2] * values[2][0] + weights[3] * values[3][
        0]
    y_val = weights[0] * values[0][1] + weights[1] * values[1][1] + weights[2] * values[2][1] + weights[3] * values[3][
        1]
    z_val = 0
    val_at_coord = (x_val, y_val, z_val)
    return val_at_coord


def init_timeline(n, renderer):
    return 0


def main():
    return 0


if __name__ == '__main__':
    main()
