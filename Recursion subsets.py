class Solution:
    def subsets(self, nums: list [int])->list[list[int]]:
        res = []
        def backtrack(i, current_subset):
            if i>= len(nums):
                res.append (current_subset.copy())
                return
            current_subset.append(nums[i])
            backtrack(i+1, current_subset)
            current_subset.pop()
            backtrack(i+1, current_subset)
            backtrack(0, [])
        return res