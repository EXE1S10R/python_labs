class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values: list) -> Node | None:
    if not values:
        return None
    head = Node(values[0])
    cur = head
    for el in values[1:]:
        cur.next = Node(el)
        cur = cur.next

    return head


def ll_to_list(head: Node) -> list:
    cur = head
    ansList = []

    while not cur is None:
        ansList.append(cur.value)
        cur = cur.next

    return ansList


def ll_length(head: Node) -> int:
    cur = head
    ln = 0

    while not cur is None:
        ln += 1
        cur = cur.next

    return ln


def ll_prepend(head: Node, value) -> Node:
    return Node(value, head)


def ll_append(head: Node, value) -> Node:
    if head is None:
        return Node(value)

    cur = head
    while not cur.next is None:
        cur = cur.next

    cur.next = Node(value)

    return head


def ll_insert(head: Node, idx: int, value) -> Node:
    if idx < 0:
        raise IndexError("Индекс выходит за пределы списка")

    if idx == 0:
        return ll_prepend(head, value)

    prev = head
    for _ in range(idx-1):
        if prev is None:
            raise IndexError("Индекс выходит за пределы списка")
        prev = prev.next

    if prev is None:
        raise IndexError("Индекс выходит за пределы списка")

    n = Node(value, prev.next)
    prev.next = n

    return head


def ll_remove(head: Node, value) -> Node | None:
    dummy = Node(".", head)
    cur = dummy
    while not cur.next is None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return dummy.next
        cur = cur.next

    raise ValueError("Указанного элемента нет в списке")


def ll_reverse(head: Node) -> Node | None:
    prev = None
    cur = head

    while not cur is None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev


def ll_repr(head: Node) -> str:
    if head is None:
        return "None"

    cur = head
    ansString = ""
    while not cur is None:
        ansString += f"[{cur.value}] -> "
        cur = cur.next

    return ansString + "None"


def ll_middle(head: Node | None) -> Node | None:
    '''★ Возвращает средний узел односвязного списка
    
    Args:
        head: Связанный список (Node)

    Returns:
        Элемент Node в центре списка или None
    '''
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def ll_has_cycle(head: Node | None) -> bool:
    '''★ Проверяет наличие цикла в списке (алгоритм Флойда)
    
    Args:
            head: Связанный список (Node)
    
    Returns:
        True если цикл есть, иначе False
    '''
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False