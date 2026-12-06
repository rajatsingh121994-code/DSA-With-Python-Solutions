a=[2,4,6,8,10,12]
target=4
#lenear search to count occurence of target in the array 
count=0
for i in range(len(a)):
    if a[i]==target:
        count+=1
print("4", count, "times")