# Homework learning outcomes: Make and complete read_three_floats, compute_quadratic, print_fancy, and def main() functions

For this homework you need to complete three tasks:

- Make the read_three_floats() function and call it inside main where indicated.
- Make the compute_quadratic() function and call it inside main where indicated.
- Make the print_fancy() function and call it inside main where indicated.

Task 1: read_three_floats

Part 1.1: define the function
The objective of this function is to read three inputs from the user and return them. The steps are detailed below:

Remove the return 1, 2, 3 line and instead:
You should use the input function to read one number using the following prompt: "give me a: "; Note that there is a space after the colon, and whatever is read is a String.
Cast the read variable into another by using the float function.
You should use the input function to read another number using the following prompt: "give me b: "; Note that there is a space after the colon, and whatever is read is a String.
Cast the read string variable into another by using the float function.
You should use the input function to read one number using the following prompt: "give me c: "; Note that there is a space after the colon, and whatever is read is a String.
Cast the read variable into another by using the float function.
Return all three numbers at the same time. Example: if you want to return variables x and y at the same time, you use the statement:
return x,y
Note that the return statement has no parentheses!

Part 1.2: call the function
Add a call to read_three_floats where indicated, inside main()
The call should invoke read_three_floats (with no arguments) and assign, as output, the three output values into three variables a, b, and c.
Note that, to "catch" multiple returned values, you need to use enough variables. Example: you know function() returns two values, and you want to call them n and m, then, you use the statement:
n, m = function()

Task 2: compute_quadratic

Part 2.1: define the function
The purpose of quadratic is to calculate and return the root(s) to the quadratic equation given three input variables x, y and z. The whole operation is shown below:

In the following instructions, the notation <something> indicates a placeholder for something you need to calculate yourself.

You need to do the following:

locate the function with name compute_quadratic;
verify it accepts three parameters, x, y, and z;
remove the pass keyword and replace it with the following steps;
inside, you should calculate the first root and save it in a variable;
Next, you should calculate the second root and save it in a variable;
Then, you should return the result of the whole operation (if the first result was called root1 and the second was called root2, then you should return root1,root2)

Part 2.2: call the function
Add a call to compute_quadratic where indicated, inside main()

The call should invoke compute_quadratic with three arguments (a, b, c) and assign, as output, the output value into one variable called abc_quadratic.

Task 3: print_fancy

Part 3.1: define the function
The purpose of print_fancy is to print the inputs obtained and the result of quadratic in a fancy format.

You need to do the following:

locate the function with name print_fancy;
verify it accepts three parameters, x, y, z and xyz_quadratic;
remove the pass keyword and instead;
It should print a row of 16 stars (*) equal to the example shown below
It prints the message: RESULTS:
Then first number:  followed by the value inside the first number;
Then second number:  followed by the value inside the second number;
Then third  number: followed by the value inside the third number;
Then quadratic result:  followed by the value inside the value of xyz_quadratic;
Finally, it should print a row of 16 equal signs (=) equal to the example shown below
Example: if the inputs of a, b, and ab_multadd are 1.5, 5.7, and 0.4, respectively, then the result of the print_fancy function should be:
****************
RESULTS:
first number: 1.5
second number: 5.7
third number: 0.4
quadratic result: (-0.07152157974633629, -3.728478420253664)
================

Part 3.2: call the function
Add a call to print_fancy where indicated, inside main()

The call should invoke print_fancy with four arguments (a, b, c, and abc_quadratic, which you defined as output of the compute_quadratic call). This call has no output.