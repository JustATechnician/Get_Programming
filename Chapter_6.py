# -*- coding: utf-8 -*-
"""
Get Programming: Learn to Code With Python

Created on Wed Apr  7 06:58:02 2021

@author: Nate
"""



"""
---------
CHAPTER 6
---------

------------------------------------------------------------------------------
# Convert a Number of Minutes to Hours and Minutes and Display the Result
------------------------------------------------------------------------------
"""
# Setup variable for entered minutes:
minutes_to_convert = 800 

# Use division to get number of full hours, store as integer:
full_hours = int(minutes_to_convert / 60)

# Minutes will be the remainder of the same division problem, using %:
full_minutes = minutes_to_convert % 60

# With the math done, we can print the result:
print(str(full_hours) + " hours and " + str(full_minutes) + " minutes")

"""
------------------------------------------------------------------------------
# Convert Temperature From Fahrenheit to Celsius and Display the Result
------------------------------------------------------------------------------
"""
# Input temperature in Fahrenheit
temp_F = 87

# Convert Fahrenheit to Celsius (rounded)
temp_C = round((temp_F - 32) / 1.8)

# Print the result
print(str(temp_F) + " degrees Fahrenheit equals " + str(temp_C) + " degress Celsius")

"""
------------------------------------------------------------------------------
# Convert Miles to Kilometers and Then Meters, and Display the Reslut
------------------------------------------------------------------------------
"""
# Enter the number of miles
num_miles = 5

# Use the formula to convert to kilometers
num_kilometers = num_miles / 0.62137

# Multiply kilometers by 1000 for meters
num_meters = num_kilometers * 1000

# Display the results in the desired format
print("miles")
print(num_miles)
print("km")
# Fancy formatting to truncate a certain amount of decimal places for floats
print("{:.5f}".format(num_kilometers))
print("meters")
print("{:.2f}".format(num_meters))

"""
------------------------------------------------------------------------------

------------------------------------------------------------------------------
"""

