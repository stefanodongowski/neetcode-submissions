class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = s.lower()
        l, r = 0, len(s) - 1
        while l != r and l < r:
            while not string[l].isalnum() and l < r:
                l += 1
            while not string[r].isalnum() and r > l:
                r -= 1
            if string[l] != string[r]:
                return False
            l += 1
            r -= 1
        return True