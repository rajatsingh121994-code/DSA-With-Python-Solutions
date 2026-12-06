a=[1,3,5,7,9,11,13]
target=7
low=0
high=len(a)-1
found=False
while low<=high:
    mid=(low+high)//2
    if a[mid]==target:
        found=True
        break
    elif a[mid]<target:
        low=mid+1
    else:
        high=mid-1
if found:
    print("7 found at index", mid)
else:
    print("7 not found")