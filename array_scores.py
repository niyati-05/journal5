import sys

if len(sys.argv) ==2:
    script_name = sys.argv[0]
    array = [None]*11
    array[10] =  sys.argv[1]
else:
    array = [1, 9, 2, 8, 3, 7, 6, 5]

   
sum_of_array = sum(array)
print("Sum of array:", sum_of_array)
average_of_array = sum_of_array / len(array)
print("Average of array:", average_of_array)

print("Maximum score:", max(array))
print("Minimum score:", min(array))