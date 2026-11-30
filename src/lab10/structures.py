from collections import deque


def stack_push(st: list, item) -> None:
    st.append(item)


def stack_pop(st: list):
    try:
        return st.pop()
    except IndexError:
        raise IndexError("Попытка удалить элемент из пустого стека")


def stack_peek(st: list):
    try:
        return st[-1]
    except:
        return None


def stack_is_empty(st) -> bool:
    try:
        st[0]
        return False
    except:
        return True


def queue_is_empty(q: deque) -> bool:
    return len(q) == 0


def queue_enqueue(q: deque, item) -> None:
    q.append(item)


def queue_dequeue(q: deque):
    if queue_is_empty(q):
        raise IndexError("Невозможно извлечь элемент: очередь пуста")
    return q.popleft()


def queue_peek(q: deque):
    if queue_is_empty(q):
        return None
    return q[0]


def is_balanced(s: str) -> bool:
    st = []
    for el in s:
        match el:
            case ")":
                if stack_peek(st) != "(":
                    return False
                else:
                    stack_pop(st)
            case "]":
                if stack_peek(st) != "[":
                    return False
                else:
                    stack_pop(st)
            case "}":
                if stack_peek(st) != "{":
                    return False
                else:
                    stack_pop(st)
            case "(" | "[" | "{":
                stack_push(st, el)
    return True


if __name__ == "__main__":
    print(is_balanced("()()[{}]"))
