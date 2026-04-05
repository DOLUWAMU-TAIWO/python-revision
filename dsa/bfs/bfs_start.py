from collections import deque
class Node:
    def __init__(self,val,left,right):
        self.val = val
        self.left = left
        self.right = right


def level_order_transversal(root: Node) -> list[list[int]]:
    # Final result: list of levels, each level is a list of integer values.
    res = []

    # Initialize a queue with one element: the root node.
    # We wrap 'root' in a list because deque() requires an iterable.
    queue = deque([root])

    # Continue BFS as long as there are nodes left to process.
    while len(queue) > 0:

        # Number of nodes currently in the queue corresponds to
        # the number of nodes in the current tree level.
        n = len(queue)

        # Temporary list to store all node values at this level.
        new_level = []

        # Process exactly 'n' nodes — the entire current level.
        for _ in range(n):

            # Remove the node at the front of the queue (FIFO behavior).
            node = queue.popleft()

            # Record this node's value in the current level list.
            new_level.append(node.val)

            # Check the node's two children (left and right)
            # and enqueue them if they exist.
            for child in [node.left, node.right]:
                if child is not None:
                    queue.append(child)

        # After processing all nodes of this level,
        # append the collected values to the result list.
        res.append(new_level)

    # Return the level-by-level traversal of the tree.
    return res

