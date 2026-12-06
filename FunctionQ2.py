def find_index(arr,target):
    #Return the index if target is found or return -1..
    for i in range (len(arr)):
        if arr[i] == target:
            return i
    return -1
numbers=[10,20,30,40]
print(find_index(numbers,30))    
print(find_index(numbers,99))    