class Solution(object):
    def isHappy(self, n):

        visited = set()

        while True:

            nsum = 0

            while n > 0:
                nsum += (n % 10)**2
                n //= 10

            if nsum == 1:
                return True

            if nsum in visited:
                return False

            visited.add(nsum)

            n = nsum