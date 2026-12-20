"""
Students find the amount of heating at Smith College met by natural gas boilers using a loop.

Learning goals:
    - Determine whether a for loop or a while loop is more appropriate in this case.
    - Realize when print(), return should be used.

Materials include this guide, Readme_Activity, and handout for students.

View the CSV file, which is the Smith heating dataset. Locate value for max heating: 17405.13823 kW.
Googled how to import CSV file to Python; if pandas is not installed, run pip install pandas in terminal first.
Make sure dataset is downloaded to same folder as other activity materials.
"""

import pandas as pd
df = pd.read_csv('SmithHeating_kWh 0.8max.xlsx - SmithHeating_kWh.csv', header=None)

"""
If a value in dataset is less than or equal to 80% of max heating, and max heating = 17405.13823 kW, that means heating is completely met by geothermal system. Zero heating met by natural gas boilers.
If a value in dataset is greater than 80% of max heating, and max heating = 17405.13823 kW, heating met by natural gas boilers = the difference between the value and 80% of max heating.

Before typing out code, discuss students' thoughts about whether a for loop or while loop is more appropriate in this case.
"""
# Students might think that they need to wait for user input, concluding that a while loop should be used.

"""
But, explain that there is no need to input specific values since each value in dataset is inspected. Use a for loop instead.
Inform students about df.iloc[:, 0], which selects all rows from the very first column of dataset.
"""

def boiler_heat():
    for num in df.iloc[:, 0]:
        if num <= 0.80 * 17405.13823:
            print("0")
        else:
            x = num - (0.80 * 17405.13823)
            print(x)
    
# Students might use return after print(x), so their code looks something like this:
#def boiler_heat():
    #for num in df.iloc[:, 0]:
        #if num <= 0.80 * 17405.13823:
            #print("0")
        #else:
            #x = num - (0.80 * 17405.13823)
            #print(x)
            #return

"""
Let students run their code. If return is used, the code stops running after the first non-zero number appears. In this activity, all the numbers should be displayed. No need to actually save or use them. Therefore, only print(x) should be used.  
Most of the numbers printed will be zero, which means that zero heating is met by natural gas boilers. They aren't needed most of the time.
"""

def main():
    boiler_heat()
    
if __name__ == "__main__":
    main()
    print("The End")
