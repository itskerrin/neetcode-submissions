# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head

        # if not head return

        # split list into two
        while fast.next and fast.next.next: # check for equal length list
            slow = slow.next
            fast = fast.next.next

        middle = slow.next
        slow.next = None

        # head is now the start of the list
        # middle is the rest of the list

        # reverse second half of the list
        prev = None
        curr = middle

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        first = head
        second = prev

        # merge lists
        
        while second:
            p1 = first.next
            p2 = second.next
            
            first.next = second
            second.next = p1
            first = p1
            second = p2