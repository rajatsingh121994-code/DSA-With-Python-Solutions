a=[10,20,30,40,50,60]
target=40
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
    print("40 found at index", mid)
else:
    print("40 not found")