class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = remove_punc(s)
            
        return s == s[::-1]

def remove_punc(s):
    res = ''
    
    for char in s: 
        if char.isalnum():
            res += char.lower()

    return res