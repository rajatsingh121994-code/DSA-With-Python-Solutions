a=[2,4,6,8,10,12]
target=14
low=0
high=len(a)-1
found=False
while low<=high:
    mid=(low + high)//2
    if a[mid]==target:
        found=True
        break
    elif a[mid]<target:
        low=mid+1
    else:
        high=mid-1
if found:
    print("14 found at index", mid)
else:
    print("14 not found")
