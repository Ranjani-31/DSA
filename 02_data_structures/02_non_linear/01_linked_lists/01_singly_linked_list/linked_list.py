class Node:
    """A node in a singly linked list."""

    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    """
    Singly Linked List implementation.

    Supports insertion, deletion, searching, traversal,
    reversal, and advanced linked list algorithms.

    Indexing is zero-based.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # ==========================================
    # 1. HELPER METHODS
    # ==========================================

    def is_empty(self):
        """Check whether the linked list is empty."""
        return self.head is None

    def length(self):
        """Return the number of nodes."""
        return self.size

    def clear(self):
        """Remove all nodes."""
        self.head = None
        self.tail = None
        self.size = 0

    def _validate_index(self, index, allow_end=False):
        """Validate an index for insertion or access."""
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("Index must be an integer")

        maximum = self.size if allow_end else self.size - 1

        if index < 0 or index > maximum:
            raise IndexError("Index out of range")

    # ==========================================
    # 2. INSERTION OPERATIONS
    # ==========================================

    def insert_at_beginning(self, data):
        """Insert a node at the beginning. O(1)."""
        new_node = Node(data)

        new_node.next = self.head
        self.head = new_node

        if self.tail is None:
            self.tail = new_node

        self.size += 1

    def insert_at_end(self, data):
        """Insert a node at the end. O(1)."""
        new_node = Node(data)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def insert_at(self, data, index):
        """Insert a node at a specified index. O(n)."""
        self._validate_index(index, allow_end=True)

        if index == 0:
            self.insert_at_beginning(data)
            return

        if index == self.size:
            self.insert_at_end(data)
            return

        new_node = Node(data)
        current = self.head

        for _ in range(index - 1):
            current = current.next

        new_node.next = current.next
        current.next = new_node

        self.size += 1

    # ==========================================
    # 3. DELETION OPERATIONS
    # ==========================================

    def delete_first(self):
        """Delete the first node. O(1)."""
        if self.is_empty():
            return None

        deleted_data = self.head.data
        self.head = self.head.next

        self.size -= 1

        if self.head is None:
            self.tail = None

        return deleted_data

    def delete_last(self):
        """Delete the last node. O(n)."""
        if self.is_empty():
            return None

        deleted_data = self.tail.data

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            current = self.head

            while current.next != self.tail:
                current = current.next

            current.next = None
            self.tail = current

        self.size -= 1
        return deleted_data

    def delete_value(self, data):
        """Delete the first occurrence of a value. O(n)."""
        if self.is_empty():
            return False

        if self.head.data == data:
            self.delete_first()
            return True

        current = self.head

        while current.next is not None:
            if current.next.data == data:
                deleted_node = current.next

                current.next = deleted_node.next

                if deleted_node == self.tail:
                    self.tail = current

                self.size -= 1
                return True

            current = current.next

        return False

    def delete_at(self, index):
        """Delete a node at a specified index. O(n)."""
        self._validate_index(index)

        if index == 0:
            return self.delete_first()

        current = self.head

        for _ in range(index - 1):
            current = current.next

        deleted_node = current.next
        current.next = deleted_node.next

        if deleted_node == self.tail:
            self.tail = current

        self.size -= 1
        return deleted_node.data

    # ==========================================
    # 4. ACCESS OPERATIONS
    # ==========================================

    def get(self, index):
        """Get the value at a specified index. O(n)."""
        self._validate_index(index)

        current = self.head

        for _ in range(index):
            current = current.next

        return current.data

    def get_first(self):
        """Return the first element."""
        if self.is_empty():
            return None

        return self.head.data

    def get_last(self):
        """Return the last element."""
        if self.is_empty():
            return None

        return self.tail.data

    def update(self, index, data):
        """Update the value at a specified index."""
        self._validate_index(index)

        current = self.head

        for _ in range(index):
            current = current.next

        old_data = current.data
        current.data = data

        return old_data

    # ==========================================
    # 5. SEARCHING OPERATIONS
    # ==========================================

    def search(self, data):
        """Check whether a value exists. O(n)."""
        current = self.head

        while current is not None:
            if current.data == data:
                return True

            current = current.next

        return False

    def index_of(self, data):
        """Return the first index of a value."""
        current = self.head
        index = 0

        while current is not None:
            if current.data == data:
                return index

            current = current.next
            index += 1

        return -1

    def count(self, data):
        """Count occurrences of a value."""
        current = self.head
        total = 0

        while current is not None:
            if current.data == data:
                total += 1

            current = current.next

        return total

    # ==========================================
    # 6. TRAVERSAL OPERATIONS
    # ==========================================

    def display(self):
        """Display all nodes."""
        current = self.head
        values = []

        while current is not None:
            values.append(str(current.data))
            current = current.next

        print(" -> ".join(values) + " -> None")

    def to_list(self):
        """Convert linked list into a Python list."""
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result

    def find_middle(self):
        """Find the middle node using slow and fast pointers."""
        if self.is_empty():
            return None

        slow = self.head
        fast = self.head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        return slow.data

    def find_nth_from_end(self, n):
        """Find the nth node from the end. n is 1-based."""
        if n <= 0 or n > self.size:
            raise IndexError("Invalid position")

        slow = self.head
        fast = self.head

        for _ in range(n):
            fast = fast.next

        while fast is not None:
            slow = slow.next
            fast = fast.next

        return slow.data

    # ==========================================
    # 7. REVERSAL OPERATIONS
    # ==========================================

    def reverse(self):
        """Reverse the linked list iteratively. O(n)."""
        previous = None
        current = self.head

        self.tail = self.head

        while current is not None:
            next_node = current.next

            current.next = previous

            previous = current
            current = next_node

        self.head = previous

    def reverse_recursive(self):
        """Reverse the linked list recursively."""

        def reverse_helper(current, previous):
            if current is None:
                return previous

            next_node = current.next
            current.next = previous

            return reverse_helper(next_node, current)

        if self.head is not None:
            self.tail = self.head
            self.head = reverse_helper(self.head, None)

    # ==========================================
    # 8. DUPLICATE OPERATIONS
    # ==========================================

    def remove_duplicates(self):
        """Remove duplicate values using a set. O(n) average."""
        seen = set()
        current = self.head
        previous = None

        while current is not None:
            if current.data in seen:
                previous.next = current.next

                if current == self.tail:
                    self.tail = previous

                self.size -= 1
            else:
                seen.add(current.data)
                previous = current

            current = current.next

    # ==========================================
    # 9. CYCLE DETECTION OPERATIONS
    # ==========================================

    def has_cycle(self):
        """Detect a cycle using Floyd's algorithm. O(n)."""
        slow = self.head
        fast = self.head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False

    def find_cycle_start(self):
        """Return the node where a cycle begins, or None."""
        slow = self.head
        fast = self.head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                slow = self.head

                while slow != fast:
                    slow = slow.next
                    fast = fast.next

                return slow

        return None

    def remove_cycle(self):
        """Remove a cycle and restore a normal linked list."""
        cycle_start = self.find_cycle_start()

        if cycle_start is None:
            return False

        current = cycle_start

        while current.next != cycle_start:
            current = current.next

        current.next = None
        self.tail = current

        # Recalculate size after removing the cycle.
        self.size = 0
        current = self.head

        while current is not None:
            self.size += 1
            current = current.next

        return True

    # ==========================================
    # 10. PALINDROME
    # ==========================================

    def is_palindrome(self):
        """Check whether the linked list is a palindrome."""
        if self.is_empty() or self.head.next is None:
            return True

        slow = self.head
        fast = self.head

        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        second_half = slow.next

        # Reverse second half.
        previous = None
        current = second_half

        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        slow.next = previous

        # Compare both halves.
        left = self.head
        right = previous
        result = True

        while right is not None:
            if left.data != right.data:
                result = False
                break

            left = left.next
            right = right.next

        # Restore original linked list.
        current = previous
        previous = None

        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        slow.next = previous

        return result

    # ==========================================
    # 11. NODE SWAPPING
    # ==========================================

    def swap_nodes(self, x, y):
        """Swap nodes containing values x and y without swapping data."""
        if x == y:
            return True

        prev_x = None
        curr_x = self.head

        while curr_x is not None and curr_x.data != x:
            prev_x = curr_x
            curr_x = curr_x.next

        prev_y = None
        curr_y = self.head

        while curr_y is not None and curr_y.data != y:
            prev_y = curr_y
            curr_y = curr_y.next

        if curr_x is None or curr_y is None:
            return False

        if prev_x is not None:
            prev_x.next = curr_y
        else:
            self.head = curr_y

        if prev_y is not None:
            prev_y.next = curr_x
        else:
            self.head = curr_x

        curr_x.next, curr_y.next = curr_y.next, curr_x.next

        if curr_x == self.tail:
            self.tail = curr_y
        elif curr_y == self.tail:
            self.tail = curr_x

        return True

    # ==========================================
    # 12. ROTATION
    # ==========================================

    def rotate(self, k):
        """Rotate the list to the right by k positions."""
        if self.size <= 1 or k == 0:
            return

        k %= self.size

        if k == 0:
            return

        new_tail_index = self.size - k - 1
        new_tail = self.head

        for _ in range(new_tail_index):
            new_tail = new_tail.next

        new_head = new_tail.next

        self.tail.next = self.head

        self.head = new_head
        self.tail = new_tail
        self.tail.next = None

    # ==========================================
    # 13. REMOVE NTH FROM END
    # ==========================================

    def remove_nth_from_end(self, n):
        """Remove the nth node from the end. n is 1-based."""
        if n <= 0 or n > self.size:
            raise IndexError("Invalid position")

        dummy = Node(None)
        dummy.next = self.head

        slow = dummy
        fast = dummy

        for _ in range(n):
            fast = fast.next

        while fast.next is not None:
            slow = slow.next
            fast = fast.next

        deleted_node = slow.next
        slow.next = deleted_node.next

        if deleted_node == self.tail:
            self.tail = None if slow == dummy else slow

        self.head = dummy.next
        self.size -= 1

        if self.size == 0:
            self.tail = None

        return deleted_node.data

    # ==========================================
    # 14. PARTITION
    # ==========================================

    def partition(self, pivot):
        """
        Rearrange nodes:
        Values less than pivot first,
        followed by values greater than or equal to pivot.
        Preserves relative order.
        """
        less_dummy = Node(None)
        greater_dummy = Node(None)

        less_tail = less_dummy
        greater_tail = greater_dummy

        current = self.head

        while current is not None:
            next_node = current.next
            current.next = None

            if current.data < pivot:
                less_tail.next = current
                less_tail = current
            else:
                greater_tail.next = current
                greater_tail = current

            current = next_node

        less_tail.next = greater_dummy.next

        self.head = (
            less_dummy.next
            if less_dummy.next is not None
            else greater_dummy.next
        )

        self.tail = (
            greater_tail
            if greater_dummy.next is not None
            else less_tail
        )

        if self.tail is not None:
            self.tail.next = None

    # ==========================================
    # 15. SORTING
    # ==========================================

    def sort(self):
        """Sort the linked list using merge sort. O(n log n)."""

        def get_middle(head):
            slow = head
            fast = head.next

            while fast is not None and fast.next is not None:
                slow = slow.next
                fast = fast.next.next

            return slow

        def merge(left, right):
            dummy = Node(None)
            tail = dummy

            while left is not None and right is not None:
                if left.data <= right.data:
                    tail.next = left
                    left = left.next
                else:
                    tail.next = right
                    right = right.next

                tail = tail.next

            tail.next = left if left is not None else right

            while tail.next is not None:
                tail = tail.next

            return dummy.next, tail

        def merge_sort(head):
            if head is None or head.next is None:
                return head, head

            middle = get_middle(head)
            right_head = middle.next
            middle.next = None

            left, _ = merge_sort(head)
            right, _ = merge_sort(right_head)

            return merge(left, right)

        if self.size <= 1:
            return

        self.head, self.tail = merge_sort(self.head)

    # ==========================================
    # 16. STRING REPRESENTATION 
    # ==========================================

    def __str__(self):
        return " -> ".join(map(str, self.to_list())) + " -> None"

    def __repr__(self):
        return f"LinkedList({self.to_list()})"
