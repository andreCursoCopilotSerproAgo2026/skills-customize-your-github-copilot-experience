# Starter code for Advanced Data Structures in Python

class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        """Add an item to the top of the stack."""
        pass

    def pop(self):
        """Remove and return the item from the top of the stack."""
        pass

    def peek(self):
        """Return the item on the top of the stack without removing it."""
        pass

    def is_empty(self):
        """Return True if the stack is empty."""
        pass

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)


class Queue:
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Add an item to the end of the queue."""
        pass

    def dequeue(self):
        """Remove and return the item at the front of the queue."""
        pass

    def is_empty(self):
        """Return True if the queue is empty."""
        pass

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)


class Graph:
    def __init__(self):
        self.adjacency = {}

    def add_edge(self, u, v):
        """Add a directed edge from u to v."""
        pass

    def dfs(self, start):
        """Return the order of nodes visited using depth-first search."""
        pass


if __name__ == '__main__':
    # Use this area to test your classes.
    # Example:
    # stack = Stack()
    # stack.push('a')
    # print(stack.pop())
    # queue = Queue()
    # queue.enqueue('x')
    # print(queue.dequeue())
    # graph = Graph()
    # graph.add_edge('A', 'B')
    # print(graph.dfs('A'))
    pass
