# ------------------------------------------------------
#        Name: Linda Zhang
#       Peers: No collaborators
#  References: hw02
# ------------------------------------------------------

# User inputs numbers for a, b, and c to get a result for the quadratic formula function

import math

# import allows access to mathematical functions such as math.sqrt()

# Task 1.1:
#  Complete the function "read_three_floats" below:
def read_three_floats():
    """Considers user inputs a,b,c

    Returns:
        float: x,y,z
    """
    # the return shown below is a placeholder to make sure this runs
    # TODO: complete the function instead of the line shown below
    x = float(input("give me a: "))
    y = float(input("give me b: "))
    z = float(input("give me c: "))
    return x,y,z
# based on hw02 code, uses symbols abc to match symbols of quadratic formula

# Task 2.1:
#  Complete the function "compute_quadratic" below:
def compute_quadratic(x, y, z):
    """Calculate root1, root2 of the quadratic formula

    Returns:
        float: root1, root2
    """
    # the pass shown below is a placeholder to make sure this runs
    # error for negative sq_root
    # TODO: complete the function instead of the line shown below
    root1 = (-y + math.sqrt((y**2) - (4 * x * z))) / (2 * x)
    root2 = (-y - math.sqrt((y**2) - (4 * x * z))) / (2 * x)
    return root1,root2
# based on hw02 code, considers multiple solutions to quadratic formula

# Task 3.1:
#  Complete the function "print_fancy" below:
def print_fancy(x, y, z, xyz_quadratic):
    """Organizes user inputs and results in a fancy format
    """
    # the pass shown below is a placeholder to make sure this runs
    # TODO: complete the function instead of the line shown below
    print("****************")
    print("RESULTS:")
    print(f"first number: {x}")
    print(f"second number: {y}")
    print(f"third number: {z}")
    print(f"quadratic result: {xyz_quadratic}")
    print("================")
# based on hw02 code, ValueError appears if there are complex solutions     
    
def main ():
    """Keeps variables local, not global
    """
    # Task 1.2:
    #  Add one line below to call read_three_floats (note that it returns three values)
    #  the call should provide no arguments
    #  store the returned values into three variables: a, b, c

    a, b, c = read_three_floats()

    # Task 2.2:
    #  Add one line below to call quadratic (note that it returns two values)
    #  the call should provide the arguments a, b, and c you obtained above;
    #  store the returned value in a variable called abc_quadratic

    abc_quadratic = compute_quadratic(a, b, c)

    # Task 3.2:
    #  Complete The line below to call print_fancy
    #  the call should provide the arguments a, b, c, and abc_quadratic you obtained above;

    print_fancy(a, b, c, abc_quadratic)


    # Do not modify this final print statement
    print("The End")

# Do not modify these two lines
if __name__ == "__main__":
    main()