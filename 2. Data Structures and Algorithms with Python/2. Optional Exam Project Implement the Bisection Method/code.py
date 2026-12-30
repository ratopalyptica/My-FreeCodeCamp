def square_root_bisection(number_to_square, tolerance=0.01, iterations_max=100):
    if number_to_square < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")
    
    if number_to_square in [0, 1]:
        print(f"The square root of {number_to_square} is {number_to_square}")
        return number_to_square

    square_min = 0
    square_max = max(number_to_square, 1)
    convergeFailure = True
    square_root = ((square_max + square_min)/2)

    for _ in range(iterations_max):

        square_root = ((square_max + square_min)/2)
        
        if (square_root * square_root - number_to_square) < 0:
            square_min = square_root
        else:
            square_max = square_root

        if square_max - square_min <= tolerance:
            convergeFailure = False
            break

    if convergeFailure:
        print(f"Failed to converge within {iterations_max} iterations")
        #print(square_root)
        #print(square_min)
        #print(square_max)
        return None
    
    print(f"The square root of {number_to_square} is approximately {square_root}")
    return square_root

print(square_root_bisection(0.25, 1e-7, 50))
print(square_root_bisection(0.001, 1e-7, 50))
