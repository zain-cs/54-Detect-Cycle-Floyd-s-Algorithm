#Implementation of Floyd's Cycle-Finding Algorithm (Tortoise and Hare Algorithm) in Python
# (For Singly Linked List)
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def create_cycle(self, pos):
        if pos < 0:
            return
        cycle_node = None
        current = self.head
        index = 0
        prev = None

        while current:
            if index == pos:
                cycle_node = current
            prev = current
            current = current.next
            index += 1

        if prev and cycle_node:
            prev.next = cycle_node

    def detect_cycle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False
# Example usage:# Create Linked List
ll = LinkedList()
for val in [1, 2, 3, 4, 5]:
    ll.insert(val)

# Create a cycle at position 2 (0-indexed)
ll.create_cycle(3)

# Detect cycle
if ll.detect_cycle():
    print("Cycle detected ✅")
else:
    print("No cycle ❌")
