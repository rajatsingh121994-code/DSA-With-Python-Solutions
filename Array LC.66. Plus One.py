def plus_one(digits: list[int]) -> list[int]:
    n = len(digits)
    
    for i in range(n - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
        
    return [1] + digits

# Khud se test cases run karke dikhana
print("Normal:", plus_one([1, 2, 3, 4]))  # [1, 2, 3, 5]
print("Carry:", plus_one([1, 2, 9, 9]))   # [1, 3, 0, 0]
print("All 9s:", plus_one([9, 9, 9, 9]))  # [1, 0, 0, 0, 0]
