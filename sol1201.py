class Solution(object):
    def nthUglyNumber(self, n, a, b, c):

        def gcd(a,b):

            if b==0:
                return a

            return gcd(b,a%b)


        def lcm(a,b):

            return a*b//gcd(a,b)


        ab = lcm(a,b)
        bc = lcm(b,c)
        ca = lcm(c,a)

        abc = lcm(ab,c)

        left = 1
        right = 2*10**9

        while left < right:

            mid = (left+right)//2

            count = (mid // a) + (mid // b) + (mid // c) \
                    - (mid // ab) - (mid // bc) - (mid // ca) \
                    + (mid // abc)

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left
            