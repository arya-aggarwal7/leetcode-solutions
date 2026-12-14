class Solution(object):
    def resultingString(self, s):

        stack = []

        for char in s:

            if stack:
                diff = abs(ord(stack[-1]) - ord(char))

                if diff == 1 or diff == 25:
                    stack.pop()

                else:
                    stack.append(char)

            else:
                stack.append(char)

        return "".join(stack)
