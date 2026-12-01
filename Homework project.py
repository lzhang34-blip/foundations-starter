# A working draft of the homework’s core task

# User inputs numbers for a, b, and c to get a result for the quadratic formula function

# Make and complete read_three_floats, compute_quadratic, print_fancy, and def main() functions

import math

# Task 1.1:
#  Complete the function "read_three_floats" below:
def read_three_floats():
    # ADD a Docstring for this function
    # the return shown below is a placeholder to make sure this runs
    # TODO: complete the function instead of the line shown below
    x = float(input("give me a: "))
    y = float(input("give me b: "))
    z = float(input("give me c: "))
    return x,y,z

# Task 2.1:
#  Complete the function "compute_quadratic" below:
def compute_quadratic(x, y, z):
    # ADD a Docstring for this function
    # the pass shown below is a placeholder to make sure this runs
    # error for negative sq_root
    # TODO: complete the function instead of the line shown below
    root1 = (-y + math.sqrt((y**2) - (4 * x * z))) / (2 * x)
    root2 = (-y - math.sqrt((y**2) - (4 * x * z))) / (2 * x)
    return root1,root2

# Task 3.1:
#  Complete the function "print_fancy" below:
def print_fancy(x, y, z, xyz_quadratic):
    # ADD a Docstring for this function
    # the pass shown below is a placeholder to make sure this runs
    # TODO: complete the function instead of the line shown below
    print("****************")
    print("RESULTS:")
    print(f"first number: {x}")
    print(f"second number: {y}")
    print(f"third number: {z}")
    print(f"quadratic result: {xyz_quadratic}")
    print("================")
    
def main ():
    # ADD a Docstring for this function
    # Task 1.2:
    #  Add one line below to call read_two_ints (note that it returns two values)
    #  the call should provide no arguments
    #  store the returned values into two variables: x and y

    a, b, c = read_three_floats()

    # Task 2.2:
    #  Add one line below to call multadd (note that it returns one value)
    #  the call should provide the arguments x, and y you obtained above;
    #  store the returned value in a variable called xy_multadd

    abc_quadratic = compute_quadratic(a, b, c)

    # Task 3.2:
    #  Complete The line below to call print_fancy
    #  the call should provide the arguments x, y, and xy_multadd you obtained above;

    print_fancy(a, b, c, abc_quadratic)


    # Do not modify this final print statement
    print("The End")

# Do not modify these two lines
if __name__ == "__main__":
    main()