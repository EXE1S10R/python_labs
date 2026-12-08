from collections import deque


def stack_push(st: list, item) -> None:
    '''Добавляет элемент в стек

    Args:
        st: Список стековый 
        item: Добавляемый элемент

    Returns:
        None

    Complexity:
        O(1)
    '''
    st.append(item)


def stack_is_empty(st: list) -> bool:
    '''Проверяет, пуст ли стек.

    Args:
        st: Список стековый

    Returns:
        True, если стек пуст, иначе False

    Complexity:
        O(1)
    '''
    return len(st) == 0


def stack_pop(st: list):
    '''Снимает верхний элемент стека и возвращает его.

    Args:
        st: Список стековый

    Returns:
        Верхний элемент стека

    Raises:
        IndexError: 
            Невозможно извлечь элемент: стек пуст

    Complexity:
        O(1)
    '''
    if stack_is_empty(st):
        raise IndexError("Невозможно извлечь элемент: стек пуст")
    return st.pop()


def stack_peek(st: list):
    '''Возвращает верхний элемент стека без удаления.

    Args:
        st: Список стековый

    Returns:
        Верхний элемент стека или None, если стек пуст

    Complexity:
        O(1)
    '''
    if stack_is_empty(st):
        return None
    return st[-1]


def queue_is_empty(q: deque) -> bool:
    '''Проверяет, пуста ли очередь.

    Args:
        q: deque очередь

    Returns:
        True, если очередь пуста, иначе False

    Complexity:
        O(1)
    '''
    return len(q) == 0


def queue_enqueue(q: deque, item) -> None:
    '''Добавляет элемент в конец очереди.

    Args:
        q: deque очередь
        item: Добавляемый элемент

    Returns:
        None

    Complexity:
        O(1)
    '''
    q.append(item)


def queue_dequeue(q: deque):
    '''Извлекает первый элемент из начала очереди и возвращает его.

    Args:
        q: deque очередь

    Returns:
        Первый элемент очереди

    Raises:
        IndexError:
            Невозможно извлечь элемент: очередь пуста

    Complexity:
        O(1)
    '''
    if queue_is_empty(q):
        raise IndexError("Невозможно извлечь элемент: очередь пуста")
    return q.popleft()


def queue_peek(q: deque):
    '''Возвращает первый элемент очереди без удаления

    Args:
        q: deque очередь

    Returns:
        Первый элемент очереди или None, если очередь пуста

    Complexity:
        O(1)
    '''
    if queue_is_empty(q):
        return None
    return q[0]


def is_balanced(s: str) -> bool:
    '''Проверяет правильность скобочной последовательности

    Args:
        s: Входная строка

    Returns:
        True, если скобки расставлены корректно, иначе False

    Complexity:
        O(n)
    '''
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
    return stack_is_empty(st)


def rpn(expr: str) -> float:
    '''★ Вычисляет значение выражения в обратной польской записи.

    Args:
        expr: Строка с ОПЗ

    Returns:
        Результат вычисления (float)

    Raises:
        ValueError:
            Пустое выражение
            Недостаточно операндов для операции
            Деление на ноль
            Неизвестный токен
            Некорректное выражение ОПЗ

    Complexity:
        O(n): один проход по токенам выражения
    '''
    tokens = expr.split()
    if not tokens:
        raise ValueError("Пустое выражение")

    st = []
    operators = {"+", "-", "*", "/"}

    for token in tokens:
        if token in operators:
            if len(st) < 2:
                raise ValueError(
                    f"Недостаточно операндов для операции '{token}'")
            b = stack_pop(st)  # первым снимаем ПРАВЫЙ операнд
            a = stack_pop(st)  # затем ЛЕВЫЙ операнд

            match token:
                case "+": stack_push(st, a + b)
                case "-": stack_push(st, a - b)
                case "*": stack_push(st, a * b)
                case "/":
                    if b == 0:
                        raise ValueError("Деление на ноль")
                    stack_push(st, a / b)
        else:
            try:
                stack_push(st, float(token))
            except ValueError:
                raise ValueError(f"Неизвестный токен: '{token}'")

    if len(st) != 1:
        raise ValueError("Некорректное выражение ОПЗ")

    return float(stack_pop(st))


if __name__ == "__main__":
    assert is_balanced("([]{})") is True
    assert is_balanced("([)]") is False
    assert is_balanced("((") is False
    assert is_balanced("))") is False
    assert is_balanced("") is True
    assert is_balanced("a + (b * [c - {d}])") is True

    assert rpn("3 4 + 2 *") == 14.0
    assert rpn("10 2 -") == 8.0
    print("В структурах всё гуд")
