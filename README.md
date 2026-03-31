# LISP Linked List Implementation

## Objective

This project is a Python implementation of a LISP-like list structure using a custom linked-list representation. The goal is to:
- Understand and experiment with LISP-style nested lists.
- Create a flexible and dynamic linked-list structure that can be traversed, modified, and displayed in multiple ways.
- Provide an educational example of recursive data structures, search, and node manipulation in Python.

Unlike typical python lists, this structure keeps the hierarchial nature of LISP and allows operations like adding/removing nodes, searching via paths, and displaying in both LISP-style and tree-arrow style.

## LISP Structure Overview

A LISP list is made up of atoms (signle values, like `A`, `B`) or nested lists, represented using parentheses. For example:

    ```
    (A (B C) D (F (G)))
    ```
The structure of this example can be explained as below:
- `A` is the first top-level node.
- `D` as the other top-level node ant it is a sibling to `A`.
- `B` and `C` are siblings and both are the children of `A`.
- `F` is the child of `D`.
- `G` is the child of `F`.

In this project, each node is represented by a `Node` object with:
- `_data`: the label of the node (e.g., `A`).
- `_child`: regerence to the first child node (or `None` if no children).
- `_next`: reference to the next sibling node (or `None` if last sibling)

The LISP class maitains:
- `_front`: the first node of the top-level list.
- `_end`: the last node if the top-level list.

Children are implemented as linked lists themselves, so the structure is recursively nested.

## Project Structure

### Classes

`Node`  
Represents a single node in the LISP structure.
- **Attributes"**
    - `_data` (str): label of the node (private, accessed via `get()` method)
    - `_child` (Node or None): first child node
    - `_next` (Node or None): next sibling node
- **Methods:**
    - `get()`: returns the node's label
    - `set(value)`: updates the node's label

`LISP`  
Represents the full LISP list structure.
- **Attributes"**
    - `_front` (Node): first top-level node
    - `_end` (Node): last top-level node

- **Core Methods:**
    - `Show(mode="lisp")`: prints the structure. `mode="lisp"` prints standard LISP parentheses, `mode="arrow"` prints tree-arrow style.
    - `Search(path)`: retrieves a node by path (list of indices representing positions in nested list).
    - `AddNode(data, path=None, as_child=False)`: adds a new node at a specified path, either as a sibling or as a child. If path is not given, the new node will be connected to the last top-level node.
    - `RemoveNode(path)`: removes a node at a given path, disconnecting it from the list (if the nodes has children, they will be deleted as well).

- **Private Helpers:**
    - `_check_path(path)`: validates a path before operations.
    - `_get_previous(path)`: determines the previous node for removal operaitons.
    - `_parse(lisp)`: parses a LISP string into the linked list structure.

- **Initialization:**
    ```Python
    lisp = LISP() # Empty list
    lisp = LISP("(A(B C)D(F(G)))") # Parse from string
    ```

## Usage Examples 
### Creating and Showing a LISP List

    ```Python
    lisp = LISP()
    lisp.AddNode("A")
    lisp.AddNode("B")
    lisp.AddNode("C", as_child=True)
    lisp.AddNode("D", as_child=True)
    lisp.AddNode("F", path=[1,1], as_child=True)

    lisp.Show(mode="lisp")
    # Output: (A B (C D (F)))

    lisp.Show(mode="arrow")
    # Output:
    # ┌── A
    # └── B
    #     ├── C
    #     └── D
    #         └── F
    ```

### Searching and Modifying Nodes

    ```Python
    node = lisp.Search([1, 1]) # path to D
    print(node.get()) # 'D'

    lisp.AddNode("G", path=[1, 1], as_child=True) # Add G as child of D
    lisp.RemoveNode([1, 1, 0]) # Remove first child of D
    lisp.Show(mode="arrow")
    # Output:
    # ┌── A
    # └── B
    #     ├── C
    #     └── D
    #         └── G
    ```

### Parsing from a LISP String

    ```Python
    lisp_string = "(A(C D) F (G (J)) D)"
    parser = LISP(lisp_string)
    parser.Show()
    # Output: (A (C D) F (G (J)) D)
    parser.Show(mode="arrow")
    # Output:
    # ┌── A
    # │   ├── C
    # │   └── D
    # ├── F
    # │   └── G
    # │       └── J
    # └── D
    ```

## Design Decisions
- Children are stored as a linked list starting from the first child. Siblings are linked via `_next`.
- `_front` and `_end` pointers provide quick access to the top-level list.
- Search is implemented using a path (list of indices), allowing precise targeting of nodes even with duplicates.
- Recursive funcitons are used for showing nested structures.
- Private helpers simplify parsing, path checks, and node traversal.
- Optional parameters like `as_child` in `AddNode()` make the structure flexible.

## Potential Future Updates
1. **Undo/Redo / Trash Bin:** Keep removed branches to allow reattachment.
2. **Unique Node IDs:** Allow fast search with duplicate labels.
3. **Optimized Parser:** Use pointers during parsing to avoid repeated searches.
4. **Extended `Show`:** Add additional visualization modes for nested lists.

## Notes
- Python does not enforce strict private variables. Attributes with `_` are considered private by convention.
- The structure is designed to be educational and flexible, demonstrating linked lists, recursion, and tree-like data structures.
- Complexity: Most operations (AddNode, Search) traverse parts of the tree recursively, so deep nesting increases execution time.

## License
MIT License