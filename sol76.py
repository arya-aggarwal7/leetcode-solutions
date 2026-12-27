class Solution(object):
    def minWindow(self, s, t):

        if len(t)>len(s):
            return ""

        required = {}
        for char in t:
            required[char] = required.get(char,0) + 1
    
        window = {}
        left = 0
        minLen = float('inf')
        start = 0

        for right in range(len(s)):

            window[s[right]] = window.get(s[right],0)+1

            valid = True

            for char in required:
                if window.get(char, 0) < required[char]:
                    valid = False
                    break

            while valid:

                if right-left+1<minLen:
                    minLen = right-left+1
                    start = left

                window[s[left]] -= 1
                left+=1 

                valid = True

                for char in required:
                    if window.get(char,0)<required[char]:
                        valid = False
                        break


        if minLen == float('inf'):
            return ""

        return s[start:start+minLen]
