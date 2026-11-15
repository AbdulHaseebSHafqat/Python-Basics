# Exercise 1: Create a 1D NumPy array of numbers from 0 to 9
import numpy as np
arr = np.arange(10)
print(arr)

# Exercise 2: Convert 1D array to 2D
# Write a code to convert a 1D array to a 2D array with 2 rows.


arr2 = np.arange(6).reshape(2,3)
print(arr2)


# Exercise 3: Print Array Attributes
# Instructions: Print the following attributes of the array:

# The shape of the array.
# The number of array dimensions.
# The size of each element in bytes.
my_array = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
print(my_array.shape)
print(my_array.ndim)
print(my_array.itemsize)

print(my_array)


# Exercise 4: Create a 3×3 NumPy array of all True
arr = np.ones((3,3) , dtype= bool)
print(arr)

# np.info(np.arange)

# Exercise 6: Create a 1D array filled with zeros and another filled with ones

arr3 = np.zeros(10)
arr4 = np.ones(10)
print(arr3)
print(arr4)

# Exercise 7: Create a 1D array of 10 evenly spaced values between 5 and 50

arr5 = np.linspace(5,50,10)
print(arr5)


# Exercise 8: Convert a Python list into a NumPy array
py_list = [1, 2, 3, 4, 5]
arr6 =np.array(py_list)
print(arr6)


arr7 = np.arange(10)
reversed_arr =  arr7[ ::-1]
print(reversed_arr)


# Exercise 11: Create a 3×3 identity matrix

arr8 = np.eye(3)
print(arr8)

# Exercise 12: Create a 4×4 array and extract its first row and last column

arr9 = np.array([[1 ,2 ,3, 4] , [5,6,7,8] , [9,10,11,12] , [13,14,15,16]])
print(arr9.shape)
print(arr9)
print(arr9[0])
print(arr9[: , -1])