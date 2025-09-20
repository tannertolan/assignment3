from node import Node

class Queue:
    """FIFO queue implemented with a singly linked list."""
    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, value):
        n = Node(value)
        if self.is_empty():
            self.front = self.rear = n
        else:
            self.rear.next = n
            self.rear = n
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        v = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self._size -= 1
        return v

    def peek(self):
        return None if self.is_empty() else self.front.value

    def __len__(self):
        return self._size

    def print_queue(self, label="Queue"):
        print(f"{label}:")
        if self.is_empty():
            print("(empty)")
            return
        cur = self.front
        while cur:
            print(f"- {cur.value}")
            cur = cur.next


def run_cli():
    queue = Queue()

    MENU = (
        "--- Help Desk Ticketing System ---\n"
        "1. Add customer\n"
        "2. Help next customer\n"
        "3. View next customer\n"
        "4. View all waiting customers\n"
        "5. Exit\n"
        "Select an option: "
    )

    while True:
        try:
            choice = input(MENU).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if choice == "1":
            name = input("Enter customer name: ").strip()
            if name:
                queue.enqueue(name)
                print(f"{name} added to the queue.")
            else:
                print("No name provided.")
        elif choice == "2":
            served = queue.dequeue()
            if served is None:
                print("No customers to help.")
            else:
                print(f"Helped: {served}")
        elif choice == "3":
            nxt = queue.peek()
            if nxt is None:
                print("No customers waiting.")
            else:
                print(f"Next customer: {nxt}")
        elif choice == "4":
            print("Waiting customers:")
            if queue.is_empty():
                print("(empty)")
            else:
                cur = queue.front
                while cur:
                    print(f"- {cur.value}")
                    cur = cur.next
        elif choice == "5":
            print("Exiting.")
            break
        else:
            print("Invalid option. Choose 1-5.")


if __name__ == "__main__":
    run_cli()
