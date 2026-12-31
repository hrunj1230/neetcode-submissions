class Solution:
    def isValid(self, s: str) -> bool:
        pair = {')': '(', ']': '[', '}': '{'}
        st = []
        for c in s:
            if c not in pair:
                st.append(c)
            elif not st or st.pop() != pair[c] :
                return False
        return not st