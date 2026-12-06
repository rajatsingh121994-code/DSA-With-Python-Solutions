class Solution:
    def scoreOfParentheses(self, s:str)->int:
        stack = [0]
        for char in s:
            if char == ("("):
                stack.append(0)
            else:
                inner_score = stack.pop()
                current_score = max(2*inner_score,1)
                stack[-1]+=current_score
        return stack[0]


# Approach: 
#Step : Intuition aur Stack Approach Samjhayein (45 Seconds)

#Ab apna main logic batayein ki aap Stack kyun use kar rahe hain.
#• Kya bolein: "Kyunki ismein nested brackets hain aur humein andar wale brackets ka score calculate karke bahar wale mein add ya multiply karna hai, iske liye Stack sabse natural data structure hai."
#• Logic explain karein:
	#• "Main stack ko [0] se initialize karunga jo humara base score track karega."
	#• "Jab bhi opening bracket '(' aayega, main stack mein ek naya 0 push karunga, kyunki ek naya depth level shuru ho raha hai."
	#• "Jab closing bracket ')' aayega, main stack ka top element pop karunga. Agar woh 0 hai, toh iska matlab yeh ek simple '()' pair tha, toh iska score 1 hoga. Agar 0 se bada hai, toh iska score 2 * popped_value hoga. Phir main is score ko stack ke naye top (outer level) mein add kar dunga."


    #• Time Complexity: O(N) — Hum string ko sirf ek baar traverse kar rahe hain.
#• Space Complexity: O(N) — Worst case mein (jaise "(((())))") stack ka size N/2 tak ja sakta hai.
