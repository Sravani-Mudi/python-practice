# import numpy as np

# print(np.__version__)
# print(np.__file__)
# print(np.array([10, 20,30]

# import numpy as np
# n=np.array([1,2,3])
# print(type(n))
# print(n)


# import numpy as np
# arr1 = np.array([10, 20, 30, 40, 50])
# arr3 = np.array([1, 2, 3])
# print(np.zeros(5))
# print(np.ones(3))
# print(np.size(arr1))
# print(np.size(arr3))
# #built - in functions
# print(np.sum(arr1))
# print(np.min(arr1))
# print(np.max(arr1))
# print(np.mean(arr1))
# print(np.median(arr1))

# arr1 = np.array([1,2,3,4,5])
# arr3 = np.
# print(np.size)



# import numpy as np
# arr1 =np.array([10,20,30,40,50])
# print(arr1+5)
# print(arr1*5)

# print(arr1.dtype)

#indexing in array
import numpy as np
arr1 = np.array([10,20,30,40,50])
print(arr1[0])
print(arr1[1:4])
print(arr1[::-1])
print(arr1[-5:])
print(arr1[-1:-6:-1])

arr1=np.arange(1,10)
print(arr1)
new_arr = arr1.reshape(3,3)
print()
print(new_arr)

arr1=np.arange(1,10)
print(arr1)
print()
new_arr = arr1.reshape(3,3)
print(np.ndim(new_arr))
print(new_arr)
