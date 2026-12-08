# Find amount of heating at Smith College met by natural gas boilers
# Import Smith heating dataset; this dataset is for "anyone with the link can view", so pandas can be used. If pandas isn't installed, run pip install pandas in terminal first.
# Locate value for max heating
# If num <= 0.80max heating, and max heating = 17405.13823 kW, print(0)
# If num > 0.80max heating, and max heating = 17405.13823 kW, heating met by natural gas boilers = boiler_heat = num - 0.80max heating, print(boiler_heat)

import pandas as pd
df = pd.read_csv('SmithHeating_kWh 0.8max.xlsx - SmithHeating_kWh.csv', header=None)

# Googled how to import Google sheets data to Python

def boiler_heat():
    for num in df.iloc[:, 0]:
        if num <= 0.80 * 17405.13823:
            print("0")
        else:
            x = num - (0.80 * 17405.13823)
            print(x)
    
# break keyword is used to exit loop

def main():
    boiler_heat()
    
if __name__ == "__main__":
    main()
    print("The End")


#Mistakes or misconceptions addressed by the activity:
# -Potential errors when importing Google sheets data to Python;
# -Figure out that for loop is more appropriate than while loop since each element in dataset is inspected;
# -Realize when print(), return should be used

#Run the code in Python by clicking green play button at upper left corner of screen Google sheets;
#Data downloaded to same folder as activity