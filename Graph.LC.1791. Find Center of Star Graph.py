class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # Pehli edge ke dono nodes nikal lo
        u = edges[0][0]
        v = edges[0][1]
        
        # Check karo kya 'u' doosri edge mein bhi hai?
        if u == edges[1][0] or u == edges[1][1]:
            return u
            
        # Agar 'u' common nahi hai, toh pakka 'v' hi center hoga
        return v
