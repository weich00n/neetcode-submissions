class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        n = len(s2)
        if m > n:
            return False
        
        s1count = [0] * 26
        s2count = [0] * 26
        
        for i in range(m):
            s1count[ord(s1[i]) - ord('a')]+=1
            s2count[ord(s2[i]) - ord('a')]+=1
        
        matches = 0
        for i in range(26):
            matches += (1 if s1count[i] == s2count[i] else 0)
        l = 0
        for r in range(m, n):
            if matches == 26:
                return True
            
            right = ord(s2[r])- ord('a')
            s2count[right] += 1

            # check if expanding the window cause things to be missed
            
            # no match to match
            if s1count[right] == s2count[right]:
                matches += 1
            # added extra element, match to no match
            elif s1count[right] + 1== s2count[right]:
                matches -= 1
            
            left = ord(s2[l]) - ord('a')
            s2count[left] -= 1

            # i removed an unimportant element
            if s1count[left] == s2count[left]:
                matches += 1
            # i removed an important element
            elif s1count[left] - 1 == s2count[left]:
                matches -= 1
            l += 1
        
        return matches == 26
                
