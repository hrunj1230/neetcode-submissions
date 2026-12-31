class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = [c.lower() for c in s if c.isalnum()] # 글자 공백 제거 , 소문자 통일
        print(res)
        l, r = 0, len(res)-1
        while l < r:
            if res[l] != res[r]:
                return False
            else:
                l = l+1
                r = r-1
        return True