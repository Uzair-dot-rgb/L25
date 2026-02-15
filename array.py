import array as arr
array1 = arr.array('i', [1, 2, 3, 2, 5])
print("The original array is: ", array1)
#Count the number of occurences of 2 in the array
print("The count of 2 in the array is: ", array1.count(2))
#Reverse an array
array1.reverse()
print("The reversed array is: ", array1)
