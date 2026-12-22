class Stack:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return self.items == []
    def push(self, item):
        self.items.insert(0, item)
    def pop(self):
        return self.items.pop(0)
    def peek(self):
        return self.items[0]
        if self.is_empty():
             return self.items[0]
        return None
    def size(self):
        return len(self.items)

def par_check(brackets):
    s = Stack()
    balanced = True
    index = 0
    while index < len(brackets) and balanced:
        if brackets[index] == '(':
            s.push(brackets[index])
        else:
            if s.is_empty():
                balanced = False
            else:
                s.pop()
        index += 1
    if balanced and s.is_empty():
        return True
    else:
        return False
print(par_check('(())'))