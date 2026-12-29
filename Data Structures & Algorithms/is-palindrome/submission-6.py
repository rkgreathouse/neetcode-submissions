class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.strip().lower().split()
        s = ''.join(s)
        s = remove_punc(s)

        if not s:
            return True
            
        return s == s[::-1]

def remove_punc(s):
    res = ''
    
    for char in s: 
        if char.isalnum():
            res += char

    return res