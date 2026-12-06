#Find the second largest number in array
def find_second_largest(numbers):
    largest=float("-inf")
    second_largest=float("-inf")
    for num in numbers:
        if num>largest:
            second_largest=largest
            largest =num
        elif num >second_largest and num != largest:
            second_largest=num
    if second_largest==float("-inf"):
                return("no second_largest number")
    return second_largest
numbers=[1,2,7,8,12,15,18,19,27]
result= find_second_largest (numbers)
print("second_largest number:",result)



