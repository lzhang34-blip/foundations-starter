# A first version of the activity’s main exercise. Include a brief outline of how the instructor will run the activity.

# Find amount of heating at Smith College met by natural gas boilers
# Import Smith heating dataset; this dataset is for "anyone with the link can view", so pandas can be used. If pandas isn't installed, run pip install pandas in terminal first.
# If num <= 0.80max heating, and max heating = 17405.13823 kW, print(0)
# If num > 0.80max heating, and max heating = 17405.13823 kW, heating met by natural gas boilers = boiler_heat = num - 0.80max heating, print(boiler_heat)
# Figure out that for loop is more appropriate than while loop since each element in dataset is inspected; realize when print(), return, and break should be used

import pandas as pd

# Googled how to import Google sheets data to Python

# Look at Google sheet itself since url isn't working

# Use while instead of for loop

def boiler_heat():
    while True:
        num = float(input("Give me a number: "))
        
        if num <= 0.80 * 17405.13823:
            print("0")
            break
        else:
            x = num - (0.80 * 17405.13823)
            print(x)
    
# break keyword is used to exit loop

def main():
    boiler_heat()
    
if __name__ == "__main__":
    main()
    print("The End")
