class Node:
    def __init__(self, data, child=None, next=None):
        self._data = data
        self._child = child
        self._next = next

    def get(self):
        return self._data

    def set(self, value):
        self._data = value


class LISP:
    def __init__(self, lisp: str = None):
        self.front = None
        self.end = None

        if lisp:
            lisp = lisp.replace(" ", "")
            if self._check_lisp(lisp):
                self._parse(lisp)

    ##---------- Private Helpers ----------##

    def _parse(self, lisp):
        length = len(lisp)
        curr_path = [-1]
        set_child = False
        for i in range(1, length - 1):
            if lisp[i] == "(":
                set_child = True
            elif lisp[i] == ")":
                curr_path.pop()
            else:
                (
                    self.AddNode(lisp[i], path=curr_path, as_child=set_child)
                    if i > 1
                    else self.AddNode(lisp[i])
                )
                if set_child:
                    curr_path += [0]
                else:
                    curr_path[len(curr_path) - 1] += 1
                set_child = False

    def _check_lisp(self, lisp):
        if len(lisp) < 3:
            raise ValueError(
                "Lisp must have at least one characters surrounded by a '(' and ')'."
            )

        if lisp[0] != "(" or lisp[len(lisp) - 1] != ")":
            raise ValueError("Lisp must start with '(' and end with ')'.")

        if lisp.count("(") != lisp.count(")"):
            raise ValueError("Parentheses are unbalance.")

        for i in range(len(lisp) - 1):
            if lisp[i] == "(" and lisp[i + 1] == "(":
                raise ValueError("Lisp string cannot have two '(' next to each other.")
            if lisp[i] == "(" and lisp[i + 1] == ")":
                raise ValueError("Lisp string cannot have empty '()' with no child.")
            if lisp[i] == ")" and lisp[i + 1] == "(":
                raise ValueError(
                    "Lisp string cannot have two ')' and '(' next to each other."
                )

        return True

    def _check_path(self, path):
        if path is None:
            return False
        if not isinstance(path, list):
            False

        return True

    def _get_previous(self, path: list):
        depth = len(path)
        if path[depth - 1] != 0:
            path[depth - 1] -= 1
            return (path, "sibling")
        else:
            newPath = path[: depth - 1]
            return (newPath, "parent")

    def _show_lisp(self, init=None, top=True):
        if self.IsEmpty():
            print("Lisp is empty.")
            return

        i = self.front if init is None else init
        if top:
            print("(", end="")

        while i is not None:
            if i._child:
                print(f"{i._data} (", end="")
                self._show_lisp(init=i._child, top=False)
                print(")", end="")
            else:
                print(i._data, end="")

            if i._next:
                print(" ", end="")

            i = i._next

        if top:
            print(")", end="")

    def _show_tree(self, node=None, prefix="", is_last=True):
        if node is None:
            node = self.front
        while node:
            connector = (
                "┌── "
                if node == self.front
                else "└── " if is_last or node._next is None else "├── "
            )
            print(prefix + connector + str(node._data))

            if node._child:
                new_prefix = prefix + "│   "
                if node._child._next:
                    self._show_tree(node._child, new_prefix, False)
                else:
                    self._show_tree(node._child, new_prefix, True)

            node = node._next
            is_last = node is None

    ##---------- Public Functions ----------##

    def IsEmpty(self):
        return self.front is None

    def Search(self, path=None):
        if not self._check_path(path) or self.IsEmpty():
            return None

        current = self.front
        depth = len(path)
        if depth == 1:
            for _ in range(path[0]):
                if current._next is None:
                    return None
                current = current._next
        else:
            for i in range(depth):
                for _ in range(path[i]):
                    if current._next is None:
                        return None
                    current = current._next

                if i < depth - 1:
                    if current._child is None:
                        return None
                    current = current._child

        return current

    def RemoveNode(self, path):
        if not self._check_path(path):
            print("ValueError: Path is not valid.")
            return

        target = self.Search(path)

        if target is None:
            print("ValueError: Path does not exist.")
            return

        if target == self.front:
            print("Warning: Front was selected. The lisp is deleted.")
            self.front = self.end = None
            return

        prev_path, prev_role = self._get_previous(path)
        prev = self.Search(prev_path)

        if prev_role == "sibling":
            prev._next = target._next
            if target == self.end:
                self.end = prev

        else:
            prev._child = target._next

    def AddNode(self, data, path=None, as_child=False, as_front=False):
        newNode = Node(data)
        if as_front:
            if self.IsEmpty():
                self.front = self.end = newNode
            else:
                newNode.next = self.front
                self.front = newNode
            if as_child:
                print(
                    "Warning: front node cannot be assigned as a child. Ignoring as_child."
                )
            return
        if path is None:
            if self.IsEmpty():
                if as_child:
                    print("Warning: Lisp is empty, added as top-level")
                self.front = newNode
                self.end = newNode
            else:
                if as_child:
                    if self.end._child is not None:
                        temp = self.end._child
                        while temp._next is not None:
                            temp = temp._next
                        temp._next = newNode
                    else:
                        self.end._child = newNode
                else:
                    self.end._next = newNode
                    self.end = newNode

        elif not self._check_path(path):
            print("ValueError: Path is not correct")
            return

        else:
            current = self.Search(path)
            if current is None:
                print("ValueError: Path is not valid")
                return

            if as_child:
                if current._child is not None:
                    current = current._child
                    while current._next is not None:
                        current = current._next
                    current._next = newNode
                else:
                    current._child = newNode
            else:
                if current._next is not None:
                    while current._next is not None:
                        current = current._next
                current._next = newNode
                if current == self.end:
                    self.end = current._next

    def Show(self, mode: str = None):
        if mode == "lisp" or mode is None:
            self._show_lisp()
        elif mode == "arrow":
            self._show_tree()
        else:
            raise ValueError("mode must be either 'lisp' or 'list' or empty.")


class Node:
    def __init__(self, data, child=None, next=None):
        self._data = data
        self._child = child
        self._next = next

    def get(self):
        return self._data

    def set(self, value):
        self._data = value


class LISP:
    def __init__(self, lisp: str = None):
        self._front = None
        self._end = None

        if lisp:
            lisp = lisp.replace(" ", "")
            if self._check_lisp(lisp):
                self._parse(lisp)

    ##---------- Private Helpers ----------##

    def _parse(self, lisp):
        length = len(lisp)
        curr_path = [-1]
        set_child = False
        for i in range(1, length - 1):
            if lisp[i] == "(":
                set_child = True
            elif lisp[i] == ")":
                curr_path.pop()
            else:
                (
                    self.AddNode(lisp[i], path=curr_path, as_child=set_child)
                    if i > 1
                    else self.AddNode(lisp[i])
                )
                if set_child:
                    curr_path += [0]
                else:
                    curr_path[len(curr_path) - 1] += 1
                set_child = False

    def _check_lisp(self, lisp):
        if len(lisp) < 3:
            raise ValueError(
                "Lisp must have at least one characters surrounded by a '(' and ')'."
            )

        if lisp[0] != "(" or lisp[len(lisp) - 1] != ")":
            raise ValueError("Lisp must start with '(' and end with ')'.")

        if lisp.count("(") != lisp.count(")"):
            raise ValueError("Parentheses are unbalance.")

        for i in range(len(lisp) - 1):
            if lisp[i] == "(" and lisp[i + 1] == "(":
                raise ValueError("Lisp string cannot have two '(' next to each other.")
            if lisp[i] == "(" and lisp[i + 1] == ")":
                raise ValueError("Lisp string cannot have empty '()' with no child.")
            if lisp[i] == ")" and lisp[i + 1] == "(":
                raise ValueError(
                    "Lisp string cannot have two ')' and '(' next to each other."
                )

        return True

    def _check_path(self, path):
        if path is None:
            return False
        if not isinstance(path, list):
            False

        return True

    def _get_previous(self, path: list):
        depth = len(path)
        if path[depth - 1] != 0:
            path[depth - 1] -= 1
            return (path, "sibling")
        else:
            newPath = path[: depth - 1]
            return (newPath, "parent")

    def _show_lisp(self, init=None, top=True):
        if self.IsEmpty():
            print("Lisp is empty.")
            return

        i = self._front if init is None else init
        if top:
            print("(", end="")

        while i is not None:
            if i._child:
                print(f"{i._data} (", end="")
                self._show_lisp(init=i._child, top=False)
                print(")", end="")
            else:
                print(i._data, end="")

            if i._next:
                print(" ", end="")

            i = i._next

        if top:
            print(")")

    def _show_tree(self, node=None, prefix="", is_last=True):
        if node is None:
            node = self._front
        while node:
            connector = (
                "┌── "
                if node == self._front
                else "└── " if is_last or node._next is None else "├── "
            )
            print(prefix + connector + str(node._data))

            if node._child:
                if node._next is not None:
                    new_prefix = prefix + "│   "
                else:
                    new_prefix = prefix + "    "
                if node._child._next:
                    self._show_tree(node._child, new_prefix, False)
                else:
                    self._show_tree(node._child, new_prefix, True)

            node = node._next
            is_last = node is None

    ##---------- Public Functions ----------##

    def IsEmpty(self):
        return self._front is None

    def Search(self, path=None):
        if not self._check_path(path) or self.IsEmpty():
            return None

        current = self._front
        depth = len(path)
        if depth == 1:
            for _ in range(path[0]):
                if current._next is None:
                    return None
                current = current._next
        else:
            for i in range(depth):
                for _ in range(path[i]):
                    if current._next is None:
                        return None
                    current = current._next

                if i < depth - 1:
                    if current._child is None:
                        return None
                    current = current._child

        return current

    def RemoveNode(self, path):
        if not self._check_path(path):
            print("ValueError: Path is not valid.")
            return

        target = self.Search(path)

        if target is None:
            print("ValueError: Path does not exist.")
            return

        if target == self._front:
            print("Warning: Front was selected. The lisp is deleted.")
            self._front = self._end = None
            return

        prev_path, prev_role = self._get_previous(path)
        prev = self.Search(prev_path)

        if prev_role == "sibling":
            prev._next = target._next
            if target == self._end:
                self._end = prev

        else:
            prev._child = target._next

    def AddNode(self, data, path=None, as_child=False, as_front=False):
        newNode = Node(data)
        if as_front:
            if self.IsEmpty():
                self._front = self._end = newNode
            else:
                newNode.next = self._front
                self._front = newNode
            if as_child:
                print(
                    "Warning: front node cannot be assigned as a child. Ignoring as_child."
                )
            return
        if path is None:
            if self.IsEmpty():
                if as_child:
                    print("Warning: Lisp is empty, added as top-level")
                self._front = newNode
                self._end = newNode
            else:
                if as_child:
                    if self._end._child is not None:
                        temp = self._end._child
                        while temp._next is not None:
                            temp = temp._next
                        temp._next = newNode
                    else:
                        self._end._child = newNode
                else:
                    self._end._next = newNode
                    self._end = newNode

        elif not self._check_path(path):
            print("ValueError: Path is not correct")
            return

        else:
            current = self.Search(path)
            if current is None:
                print("ValueError: Path is not valid")
                return

            if as_child:
                if current._child is not None:
                    current = current._child
                    while current._next is not None:
                        current = current._next
                    current._next = newNode
                else:
                    current._child = newNode
            else:
                if current._next is not None:
                    while current._next is not None:
                        current = current._next
                current._next = newNode
                if current == self._end:
                    self._end = current._next

    def Show(self, mode: str = None):
        if mode == "lisp" or mode is None:
            self._show_lisp()
        elif mode == "arrow":
            self._show_tree()
        else:
            raise ValueError("mode must be either 'lisp' or 'list' or empty.")
