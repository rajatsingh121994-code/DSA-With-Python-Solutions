a=[3,7,11,15,20,24]
target=15
found=False
for i in range(len(a)):
    if a[i]==15:
        found=True
        break
if found:
    print("15 found at index", i)
else:
      print("15 not found")