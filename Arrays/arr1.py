from array import array as arr

arr1 = arr('i',[1,2,3,4,5])
print(arr1)

#array with double values
arr2 = arr('d',[1.2,2.3,3.4])
print(arr2)

#update an array
#Add an item to the end of array
arr1.append(6)
print(arr1)

#Add an item to any index
arr1.insert(3,900000)
print(arr1)

#extend an array
arr1.extend([7,8,9])
print(arr1)

#Traverse an array
for i in arr1:
    print(i)


#Access array elemts
print(arr1[3])


#Delete an item from array
#Delete an item from end of array
popedItem = arr1.pop()
print(arr1)
print(popedItem)

#Delete an item from any index
arr1.remove(900000)
print(arr1)