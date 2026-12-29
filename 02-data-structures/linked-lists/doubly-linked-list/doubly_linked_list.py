
class Node:
    """A node in a doubly linked list."""

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """
    Doubly Linked List implementation.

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
        """Check whether the list is empty."""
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
        """Validate an index."""
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("Index must be an integer")

        maximum = self.size if allow_end else self.size - 1

        if index < 0 or index > maximum:
            raise IndexError("Index out of range")

    def _get_node(self, index):
        """Return the node at an index."""
        self._validate_index(index)

        # Traverse from the closest end.
        if index < self.size // 2:
            current = self.head

            for _ in range(index):
                current = current.next

        else:
            current = self.tail

            for _ in range(self.size - 1 - index):
                current = current.prev

        return current

    # ==========================================
    # 2. INSERTION OPERATIONS
    # ==========================================

    def insert_at_beginning(self, data):
        """Insert a node at the beginning. O(1)."""
        new_node = Node(data)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self.size += 1

    def insert_at_end(self, data):
        """Insert a node at the end. O(1)."""
        new_node = Node(data)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def insert_at(self, data, index):
        """Insert a node at a specified index."""
        self._validate_index(index, allow_end=True)

        if index == 0:
            self.insert_at_beginning(data)
            return

        if index == self.size:
            self.insert_at_end(data)
            return

        current = self._get_node(index)
        new_node = Node(data)

        previous = current.prev

        new_node.prev = previous
        new_node.next = current

        previous.next = new_node
        current.prev = new_node

        self.size += 1

    # ==========================================
    # 3. DELETION OPERATIONS
    # ==========================================

    def delete_first(self):
        """Delete the first node. O(1)."""
        if self.is_empty():
            return None

        deleted_data = self.head.data

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        self.size -= 1

        return deleted_data

    def delete_last(self):
        """Delete the last node. O(1)."""
        if self.is_empty():
            return None

        deleted_data = self.tail.data

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        self.size -= 1

        return deleted_data

    def delete_value(self, data):
        """Delete the first occurrence of a value. O(n)."""
        current = self.head

        while current is not None:
            if current.data == data:

                if current == self.head:
                    self.delete_first()
                    return True

                if current == self.tail:
                    self.delete_last()
                    return True

                current.prev.next = current.next
                current.next.prev = current.prev

                self.size -= 1
                return True

            current = current.next

        return False

    def delete_at(self, index):
        """Delete a node at a specified index."""
        self._validate_index(index)

        if index == 0:
            return self.delete_first()

        if index == self.size - 1:
            return self.delete_last()

        current = self._get_node(index)

        current.prev.next = current.next
        current.next.prev = current.prev

        self.size -= 1

        return current.data

    # ==========================================
    # 4. ACCESS OPERATIONS
    # ==========================================

    def get(self, index):
        """Get the value at an index."""
        return self._get_node(index).data

    def get_first(self):
        """Return the first element."""
        return None if self.is_empty() else self.head.data

    def get_last(self):
        """Return the last element."""
        return None if self.is_empty() else self.tail.data

    def update(self, index, data):
        """Update the value at an index."""
        current = self._get_node(index)

        old_data = current.data
        current.data = data

        return old_data

    # ==========================================
    # 5. SEARCHING OPERATIONS
    # ==========================================

    def search(self, data):
        """Check whether a value exists."""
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
        """Display nodes from head to tail."""
        current = self.head
        values = []

        while current is not None:
            values.append(str(current.data))
            current = current.next

        print("None <-> " + " <-> ".join(values) + " <-> None")

    def display_reverse(self):
        """Display nodes from tail to head."""
        current = self.tail
        values = []

        while current is not None:
            values.append(str(current.data))
            current = current.prev

        print("None <-> " + " <-> ".join(values) + " <-> None")

    def to_list(self):
        """Convert linked list into a Python list."""
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result

    def to_reverse_list(self):
        """Convert linked list into a reversed Python list."""
        result = []
        current = self.tail

        while current is not None:
            result.append(current.data)
            current = current.prev

        return result

    def find_middle(self):
        """Find middle node using slow and fast pointers."""
        if self.is_empty():
            return None

        slow = self.head
        fast = self.head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        return slow.data

    def find_nth_from_end(self, n):
        """Find nth node from the end. n is 1-based."""
        if not isinstance(n, int) or isinstance(n, bool):
            raise TypeError("n must be an integer")

        if n <= 0 or n > self.size:
            raise IndexError("Invalid position")

        current = self.tail

        for _ in range(n - 1):
            current = current.prev

        return current.data

    # ==========================================
    # 7. REVERSAL OPERATIONS
    # ==========================================

    def reverse(self):
        """Reverse the list iteratively. O(n)."""
        current = self.head

        while current is not None:
            # Exchange previous and next pointers.
            current.prev, current.next = (
                current.next,
                current.prev
            )

            # Move using the original next pointer.
            current = current.prev

        self.head, self.tail = self.tail, self.head

    def reverse_recursive(self):
        """Reverse the list recursively."""

        def reverse_helper(current):
            if current is None:
                return

            current.prev, current.next = (
                current.next,
                current.prev
            )

            # After swapping, prev points to original next.
            reverse_helper(current.prev)

        reverse_helper(self.head)

        self.head, self.tail = self.tail, self.head

    # ==========================================
    # 8. DUPLICATE OPERATIONS
    # ==========================================

    def remove_duplicates(self):
        """Remove duplicate values using a set. O(n) average."""
        seen = set()
        current = self.head

        while current is not None:
            next_node = current.next

            if current.data in seen:

                if current == self.head:
                    self.delete_first()

                elif current == self.tail:
                    self.delete_last()

                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev
                    self.size -= 1

            else:
                seen.add(current.data)

            current = next_node

    # ==========================================
    # 9. CYCLE DETECTION OPERATIONS
    # ==========================================

    def has_cycle(self):
        """Detect a cycle using Floyd's algorithm."""
        slow = self.head
        fast = self.head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False

    def find_cycle_start(self):
        """Return the node where a cycle begins."""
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
        """Remove a cycle and restore the list."""
        cycle_start = self.find_cycle_start()

        if cycle_start is None:
            return False

        current = cycle_start

        while current.next != cycle_start:
            current = current.next

        current.next = None
        self.tail = current

        # Recalculate previous pointers and size.
        self.size = 0
        current = self.head
        previous = None

        while current is not None:
            current.prev = previous
            previous = current
            current = current.next
            self.size += 1

        self.tail = previous

        return True

    # ==========================================
    # 10. PALINDROME
    # ==========================================

    def is_palindrome(self):
        """Check palindrome using both ends. O(n)."""
        if self.size <= 1:
            return True

        left = self.head
        right = self.tail

        for _ in range(self.size // 2):
            if left.data != right.data:
                return False

            left = left.next
            right = right.prev

        return True

    # ==========================================
    # 11. NODE SWAPPING
    # ==========================================

    def swap_nodes(self, x, y):
        """Swap nodes containing x and y without swapping data."""
        if x == y:
            return self.search(x)

        node_x = self.head
        node_y = self.head

        while node_x is not None and node_x.data != x:
            node_x = node_x.next

        while node_y is not None and node_y.data != y:
            node_y = node_y.next

        if node_x is None or node_y is None:
            return False

        # Ensure node_x comes before node_y when adjacent.
        if node_y.next == node_x:
            node_x, node_y = node_y, node_x

        # Adjacent nodes.
        if node_x.next == node_y:
            before = node_x.prev
            after = node_y.next

            if before:
                before.next = node_y
            else:
                self.head = node_y

            if after:
                after.prev = node_x
            else:
                self.tail = node_x

            node_y.prev = before
            node_y.next = node_x

            node_x.prev = node_y
            node_x.next = after

            return True

        # Non-adjacent nodes.
        prev_x = node_x.prev
        next_x = node_x.next

        prev_y = node_y.prev
        next_y = node_y.next

        if prev_x:
            prev_x.next = node_y
        else:
            self.head = node_y

        if next_x:
            next_x.prev = node_y

        if prev_y:
            prev_y.next = node_x
        else:
            self.head = node_x

        if next_y:
            next_y.prev = node_x
        else:
            self.tail = node_x

        node_x.prev, node_x.next = prev_y, next_y
        node_y.prev, node_y.next = prev_x, next_x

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

        new_tail = self._get_node(self.size - k - 1)
        new_head = new_tail.next

        # Connect old tail with old head.
        self.tail.next = self.head
        self.head.prev = self.tail

        # Break at new tail.
        new_tail.next = None
        new_head.prev = None

        self.head = new_head
        self.tail = new_tail

    # ==========================================
    # 13. REMOVE NTH FROM END
    # ==========================================

    def remove_nth_from_end(self, n):
        """Remove nth node from the end. n is 1-based."""
        if not isinstance(n, int) or isinstance(n, bool):
            raise TypeError("n must be an integer")

        if n <= 0 or n > self.size:
            raise IndexError("Invalid position")

        index = self.size - n

        return self.delete_at(index)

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
        less_head = None
        less_tail = None

        greater_head = None
        greater_tail = None

        current = self.head

        while current is not None:
            next_node = current.next

            # Detach current node.
            current.prev = None
            current.next = None

            if current.data < pivot:

                if less_head is None:
                    less_head = current
                    less_tail = current
                else:
                    less_tail.next = current
                    current.prev = less_tail
                    less_tail = current

            else:

                if greater_head is None:
                    greater_head = current
                    greater_tail = current
                else:
                    greater_tail.next = current
                    current.prev = greater_tail
                    greater_tail = current

            current = next_node

        # Join both partitions.
        if less_tail is not None:
            less_tail.next = greater_head

        if greater_head is not None:
            greater_head.prev = less_tail

        self.head = less_head if less_head is not None else greater_head
        self.tail = greater_tail if greater_tail is not None else less_tail

    # ==========================================
    # 15. SORTING
    # ==========================================

    def sort(self):
        """Sort using merge sort. O(n log n)."""

        def merge(left, right):
            dummy = Node(None)
            tail = dummy

            while left is not None and right is not None:

                if left.data <= right.data:
                    selected = left
                    left = left.next
                else:
                    selected = right
                    right = right.next

                tail.next = selected
                selected.prev = tail if tail != dummy else None
                tail = selected

            remaining = left if left is not None else right

            while remaining is not None:
                next_node = remaining.next

                tail.next = remaining
                remaining.prev = tail if tail != dummy else None

                tail = remaining
                remaining = next_node

            tail.next = None

            return dummy.next, tail

        def merge_sort(head):
            if head is None or head.next is None:
                return head, head

            slow = head
            fast = head.next

            while fast is not None and fast.next is not None:
                slow = slow.next
                fast = fast.next.next

            right_head = slow.next
            slow.next = None

            if right_head is not None:
                right_head.prev = None

            left, _ = merge_sort(head)
            right, _ = merge_sort(right_head)

            return merge(left, right)

        if self.size <= 1:
            return

        self.head, self.tail = merge_sort(self.head)

        if self.head is not None:
            self.head.prev = None

        if self.tail is not None:
            self.tail.next = None

    # ==========================================
    # 16. STRING REPRESENTATION
    # ==========================================

    def __str__(self):
        return (
            "None <-> "
            + " <-> ".join(map(str, self.to_list()))
            + " <-> None"
        )

    def __repr__(self):
        return f"DoublyLinkedList({self.to_list()})"


