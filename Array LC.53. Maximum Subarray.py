class Solution:
    def maximumSubarray(self, nums: list[int]) -> int:
        max_sum = nums[0]
        current_sum = nums[0]
        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)
        return max_sum

#1. Brute Force se Shuruat (30 seconds):
#• Seedha Kadane's code likhne ke bajaye pehle bolo: "Sabse pehle dimag me Brute Force aata hai jisme hum do nested loops lagakar saari subarrays ka sum nikalenge, par usme O(n²) time lagega."
#"Maine isme Kadane's Algorithm use kiya hai, jo ek Space-Optimized Dynamic Programming approach hai. Isme hum har element par check karte hain ki pichhle running sum ko carry forward karna better hai ya current element se nayi subarray start karna, jisse time O(n) aur extra space O(1) lagta hai."
#Time Complexity: O(n) — Humne poore array ko sirf ek baar traverse kiya hai.
#Space Complexity: O(1) — Sirf do variables (current_sum aur max_sum) use hue hain, koi extra array nahi banaya.