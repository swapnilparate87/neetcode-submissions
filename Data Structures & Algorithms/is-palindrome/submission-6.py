class Solution:
    def isPalindrome(self, s: str) -> bool:
        S = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
        left = 0
        right = len(S)-1

        while left<right:
            if S[left]!=S[right]:
                return False
            else:
                left += 1
                right -= 1

        return True

