class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def insertionSortList(self, head):

        dummy = ListNode(0)
        dummy.next = head
        temp  = dummy

        slow = head
        fast = head.next if head else None

        while fast:

            if fast.val < slow.val:

                while temp != slow:

                    if temp.next.val > fast.val:
                        nxt = fast.next
                        slow.next = nxt
                        p = temp.next
                        temp.next = fast
                        fast.next = p

                        break

                    else:

                        temp = temp.next

                temp = dummy
                fast = slow.next

            else:

                slow  = fast
                fast = fast.next


        return dummy.next


                
