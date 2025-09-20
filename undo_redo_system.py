from node import Node

class Stack:
    """LIFO stack implemented with a singly linked list."""
    def __init__(self):
        self.top = None
        self._size = 0

    def is_empty(self):
        return self.top is None

    def push(self, value):
        n = Node(value)
        n.next = self.top
        self.top = n
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None
        v = self.top.value
        self.top = self.top.next
        self._size -= 1
        return v

    def peek(self):
        return None if self.is_empty() else self.top.value

    def __len__(self):
        return self._size

    def print_stack(self, label="Stack"):
        print(f"{label}:")
        if self.is_empty():
            print("(empty)")
            return
        cur = self.top
        while cur:
            print(f"- {cur.value}")
            cur = cur.next


def run_cli():
    undo_stack = Stack()
    redo_stack = Stack()

    MENU = (
        "--- Undo/Redo Manager ---\n"
        "1. Perform action\n"
        "2. Undo\n"
        "3. Redo\n"
        "4. View Undo Stack\n"
        "5. View Redo Stack\n"
        "6. Exit\n"
        "Select an option: "
    )

    while True:
        try:
            choice = input(MENU).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ").strip()
            if action:
                undo_stack.push(action)
                # Clear redo history on new action
                redo_stack = Stack()
                print(f"Action performed: {action}")
            else:
                print("No action provided.")
        elif choice == "2":
            v = undo_stack.pop()
            if v is None:
                print("No actions to undo")
            else:
                redo_stack.push(v)
                print(f"Undid action: {v}")
        elif choice == "3":
            v = redo_stack.pop()
            if v is None:
                print("No actions to redo")
            else:
                undo_stack.push(v)
                print(f"Redid action: {v}")
        elif choice == "4":
            undo_stack.print_stack("Undo Stack")
        elif choice == "5":
            redo_stack.print_stack("Redo Stack")
        elif choice == "6":
            print("Exiting.")
            break
        else:
            print("Invalid option. Choose 1-6.")


if __name__ == "__main__":
    run_cli()
