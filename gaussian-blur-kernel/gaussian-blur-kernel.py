import math

def gaussian_kernel(size: int, sigma: float) -> list:
    """
    Returns a square two-dimensional list.
    """
    # Write code here
    center_coord = size // 2
    out = []
    total = 0.0
    for i in range(size):
        row = []
        x = i - center_coord
        for j in range(size):
            y = j - center_coord
            gauss = math.exp(-(x*x+y*y)/(2*sigma*sigma))
            total += gauss
            row.append(gauss)
        out.append(row)

    for i in range(size):
        for j in range(size):
            out[i][j] = out[i][j] / total
    return out