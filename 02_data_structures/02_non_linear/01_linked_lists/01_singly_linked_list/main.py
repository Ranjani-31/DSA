
from linked_list import LinkedList


def main():
    ll = LinkedList()

    # Insertion
    print("INSERTION")
    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_end(30)
    ll.insert_at_beginning(5)
    ll.insert_at(15, 2)

    print(ll)
    print("Length:", ll.length())

    # Access
    print("\nACCESS")
    print("First:", ll.get_first())
    print("Last:", ll.get_last())
    print("Index 2:", ll.get(2))

    # Searching
    print("\nSEARCHING")
    print("Search 20:", ll.search(20))
    print("Index of 30:", ll.index_of(30))
    print("Count of 10:", ll.count(10))

    # Deletion
    print("\nDELETION")
    ll.delete_first()
    ll.delete_last()
    ll.delete_value(15)
    print(ll)

    # Reversal
    print("\nREVERSAL")
    ll.reverse()
    print(ll)

    # Advanced operations
    print("\nADVANCED")
    print("Middle:", ll.find_middle())
    print("Nth from end:", ll.find_nth_from_end(1))

    ll.insert_at_end(20)
    ll.insert_at_end(20)
    ll.remove_duplicates()
    print("After removing duplicates:", ll)

    print("Is palindrome:", ll.is_palindrome())

    ll.sort()
    print("After sorting:", ll)

    ll.rotate(1)
    print("After rotation:", ll)

    # Clear
    print("\nCLEAR")
    ll.clear()
    print("Is empty:", ll.is_empty())
    print(ll)


if __name__ == "__main__":
    main()
