class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ", "")
        s = re.sub(r'[^a-zA-Z0-9]', '', s)
        s = s.lower()
        reversedString = s[::-1]
        print(s)
        print(reversedString)
        if (s == reversedString):
            return True
        return False
        