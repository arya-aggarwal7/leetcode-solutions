class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None

# class Solution(object):
#     def getIntersectionNode(self, headA, headB):

#         a = headA
#         b = headB

#         while a is not b:

#             a = a.next if a else headB
#             b = b.next if b else headA

#         return a


class Solution(object):
    def getIntersectionNode(self, headA, headB):

        visited = set()

        a = headA

        while a:
            visited.add(a)
            a = a.next

        b = headB

        while b:
            if b in visited:
                return b

            b = b.next

        return None