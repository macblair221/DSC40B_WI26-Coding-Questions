def histogram(points, bins):

    """Efficiently computes a histogram.


    Assumes that both `points` and `bins` are sorted in ascending order to

    avoid looping through all bins for each point.


    """
    n = len(points)
    densities = []

    i = 0
    for a,b in bins:
        count = 0

        while i < n and points[i] < a:  # Moves pointer to first element of bin
            i += 1
            
        j = i
        while j < n and points[j] < b:      # Counts point in a bin
            count += 1
            j += 1

        i = j  # updates points to start of next bin

        width = b - a
        density = count / (n * width) if n > 0 else 0
        densities.append(density)

    return densities


