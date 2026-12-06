# array list of numbers
a=[5,12,18,25,31,40]
# linear search of a target number in the array 
target=18
found=False
for i in range(len(a)):
    if a[i]==18:
     found=True
    break
if found:
    print("18 found at index", i)
else:
    print("18 not found")