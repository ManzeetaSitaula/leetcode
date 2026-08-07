"""
LeetCode 2: Add Two Numbers
https://leetcode.com/problems/add-two-numbers/

Difficulty:
Medium

Primary Topic:
Linked List

Other Topics:
Math
Simulation

Problem Summary:
You are given two non-empty linked lists representing two non-negative
integers. Each node stores a single digit, and the digits are stored
in reverse order.

Add the two numbers and return the sum as a new linked list.
Each node in the returned list should contain one digit, also stored
in reverse order.

Approach:
Use a dummy node to simplify building the answer.

Maintain a pointer to the current node of the result list and a
variable called `carry`.

While either linked list still has nodes or there is a remaining carry:

1. Read the current digit from each linked list.
   If a list has ended, treat its value as 0.

2. Compute:
       total = digit1 + digit2 + carry

3. Create a new node containing:
       total % 10

4. Update the carry:
       carry = total // 10

5. Move to the next node in both linked lists.

Continue until both lists are exhausted and carry becomes zero.

Finally, return the node after the dummy node.

Why This Works:
Elementary-school addition is performed one digit at a time from the
least significant digit to the most significant digit.

Since the linked lists already store digits in reverse order,
we can process them from head to tail without reversing either list.

The carry correctly handles sums greater than or equal to 10, and the
dummy node removes the need for special handling of the first node.

Time Complexity:
O(max(m, n)), because each node of both linked lists is visited once.

Space Complexity:
O(max(m, n)), because a new linked list is created to store the answer.

Why not convert the linked lists into integers?
Although converting both linked lists into integers, adding them, and
creating a new linked list sounds easier, it is not a good approach.

The linked lists may contain up to 100 digits, which can exceed the
range of standard integer data types in many programming languages.

The intended solution performs digit-by-digit addition directly on the
linked lists, making it efficient and scalable.
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def addTwoNumbers(self, l1, l2):

        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 or l2 or carry:

            digit1 = l1.val if l1 else 0
            digit2 = l2.val if l2 else 0

            total = digit1 + digit2 + carry

            carry = total // 10

            current.next = ListNode(total % 10)
            current = current.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return dummy.next