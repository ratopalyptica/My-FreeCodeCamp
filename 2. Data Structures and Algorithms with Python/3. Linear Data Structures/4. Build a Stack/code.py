def init_stack():
    stack = {"collection": []}
    return stack

def push(stack, element):
    stack["collection"].append(element)

def pop(stack):
    if len(stack["collection"]) == 0:
        return None
    else:
        return stack["collection"].pop()

def peek(stack):
    if len(stack["collection"]) == 0:
        return None
    else:
        return stack["collection"][-1]

def is_empty(stack):
    if len(stack["collection"]) == 0:
        return True
    return False

def clear(stack):
    stack["collection"].clear()

