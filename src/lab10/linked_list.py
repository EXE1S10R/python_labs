class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class DoublyNode:
    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next


def ll_from_list(values: list) -> Node | None:
    '''Собирает односвязный список из обычного списка.

    Args:
        values: Список элементов

    Returns:
        Голова односвязного списка (Node) или None

    Complexity:
        O(n)
    '''
    if not values:
        return None
    head = Node(values[0])
    cur = head
    for el in values[1:]:
        cur.next = Node(el)
        cur = cur.next

    return head


def ll_to_list(head: Node | None) -> list:
    '''Преобразует односвязный список в обычный.

    Args:
        head: Голова односвязного списка или None

    Returns:
        Список значений

    Complexity:
        O(n)
    '''
    cur = head
    ansList = []

    while not cur is None:
        ansList.append(cur.value)
        cur = cur.next

    return ansList


def ll_length(head: Node | None) -> int:
    '''Считает количество узлов в односвязном списке.

    Args:
        head: Голова односвязного списка или None

    Returns:
        Количество узлов (int)

    Complexity:
        O(n)
    '''
    cur = head
    ln = 0

    while not cur is None:
        ln += 1
        cur = cur.next

    return ln


def ll_prepend(head: Node | None, value) -> Node:
    '''Добавляет элемент в начало односвязного списка.

    Args:
        head: Текущая голова списка или None
        value: Добавляемое значение

    Returns:
        Новая голова списка (Node)

    Complexity:
        O(1)
    '''
    return Node(value, head)


def ll_append(head: Node | None, value) -> Node:
    '''Добавляет элемент в конец односвязного списка.

    Args:
        head: Текущая голова списка или None
        value: Добавляемое значение

    Returns:
        Голова списка

    Complexity:
        O(n)
    '''
    if head is None:
        return Node(value)

    cur = head
    while not cur.next is None:
        cur = cur.next

    cur.next = Node(value)

    return head


def ll_insert(head: Node | None, idx: int, value) -> Node | None:
    '''Вставляет элемент по индексу в односвязный список.

    Args:
        head: Голова списка или None
        idx: Позиция вставки в диапазоне [0, len]
        value: Вставляемое значение

    Returns:
        Голова списка (Node)

    Raises:
        IndexError: Индекс выходит за пределы списка

    Complexity:
        O(n)
    '''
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


def ll_remove(head: Node | None, value) -> Node | None:
    '''Удаляет первое вхождение значения value из односвязного списка.

    Args:
        head: Голова списка или None
        value: Искомое значение

    Returns:
        Голова списка (Node) или None

    Raises:
        ValueError: Указанного элемента нет в списке

    Complexity:
        O(n)
    '''
    dummy = Node(".", head)
    cur = dummy
    while not cur.next is None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return dummy.next
        cur = cur.next

    raise ValueError("Указанного элемента нет в списке")


def ll_reverse(head: Node | None) -> Node | None:
    '''Разворачивает односвязный список на месте.

    Args:
        head: Голова списка или None

    Returns:
        Новая голова развернутого списка или None

    Complexity:
        O(n) по времени, O(1) дополнительной памяти
    '''
    prev = None
    cur = head

    while not cur is None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev


def ll_repr(head: Node | None) -> str:
    '''Возвращает строковое представление односвязного списка.

    Args:
        head: Голова односвязного списка или None

    Returns:
        Строка вида "[1] -> [2] -> [3] -> None" или "None"

    Complexity:
        O(n)
    '''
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


def dll_from_list(values: list) -> DoublyNode | None:
    '''★ Собирает двусвязный список из обычного списка.

    Args:
        values: Список элементов

    Returns:
        Двусвязный список или None
    '''
    if not values:
        return None

    head = DoublyNode(values[0])
    cur = head
    for el in values[1:]:
        cur.next = DoublyNode(el, prev=cur)
        cur = cur.next

    return head


def dll_append(head: DoublyNode | None, value) -> DoublyNode:
    '''★ Добавляет элемент в конец двусвязного списка.

    Args:
        head: Двусвязный список
        value: Значение которое надо вставить

    Returns:
        Двусвязный список или None
    '''
    if head is None:
        return DoublyNode(value)

    cur = head
    while cur.next is not None:
        cur = cur.next

    cur.next = DoublyNode(value, prev=cur)
    return head


def dll_repr(head: DoublyNode | None) -> str:
    '''★ Строковое представление: None <- [A] <-> [B] <-> [C] -> None.

    Args:
        head: Двусвязный список
    
    Returns:
        Строка формата: None <- [A] <-> [B] <-> [C] -> None
    '''
    if head is None:
        return "None"

    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next

    return "None <- " + " <-> ".join(parts) + " -> None"


if __name__ == "__main__":
    h = ll_from_list([1, 2, 3, 4, 5])
    print("До ll_reverse:   ", ll_repr(h))
    h = ll_reverse(h)
    print("После ll_reverse:", ll_repr(h))

    mid = ll_middle(h)
    print("Середина (★):    ", mid.value if mid else None)
    print("Есть цикл (★):   ", ll_has_cycle(h))

    dh = dll_from_list(["A", "B"])
    dh = dll_append(dh, "C")
    print("Двусвязный (★):  ", dll_repr(dh))