a=[10,20,30,40,50]
target=40
found=False
for i in range(len(a)):
    if a[i]==40:
        found=True
        break
if found:
     print("40 found at index", i)
else:
    print("40 not found")