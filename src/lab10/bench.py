import timeit
from collections import deque
from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n: int, repeats: int = 3) -> tuple[float, float]:
    '''Сравнивает время: list.pop(0) и deque.popleft() n раз.

    Args:
        n: Количество элементов в очереди
        repeats: Количество повторов. Defaults: 3

    Returns:
        Кортеж (время list.pop(0), время deque.popleft()) в секундах
    '''
    list_times = []
    for _ in range(repeats):
        lst = list(range(n))

        def run_list_pop():
            for _ in range(n):
                lst.pop(0)

        list_times.append(timeit.timeit(run_list_pop, number=1))

    deque_times = []
    for _ in range(repeats):
        dq = deque(range(n))

        def run_deque_pop():
            for _ in range(n):
                dq.popleft()

        deque_times.append(timeit.timeit(run_deque_pop, number=1))

    return min(list_times), min(deque_times)


def bench_prepend(n: int, repeats: int = 3) -> tuple[float, float]:
    '''Сравнивает время: list.insert(0, x) против ll_prepend.

    Args:
        n: Количество вставляемых элементов
        repeats: Количество повторов. Defaults: 3

    Returns:
        Кортеж (время list.insert(0, x), время ll_prepend) в секундах
    '''
    def run_list_insert():
        lst = []
        for x in range(n):
            lst.insert(0, x)

    def run_ll_prepend():
        head = None
        for x in range(n):
            head = ll_prepend(head, x)

    t_list = min(timeit.repeat(run_list_insert, number=1, repeat=repeats))
    t_ll = min(timeit.repeat(run_ll_prepend, number=1, repeat=repeats))
    return t_list, t_ll


def main() -> None:
    sizes = [10000, 100000]
    rows = []

    for n in sizes:
        t_list_q, t_dq = bench_queue(n)
        ratio_q = t_list_q / t_dq if t_dq > 0 else 0.0
        rows.append((
            "queue_pop(0)_vs_popleft",
            n,
            round(t_list_q, 6),
            round(t_dq, 6),
            round(ratio_q, 2),
        ))

    for n in sizes:
        t_list_ins, t_ll = bench_prepend(n)
        ratio_ins = t_list_ins / t_ll if t_ll > 0 else 0.0
        rows.append((
            "prepend_insert(0)_vs_ll",
            n,
            round(t_list_ins, 6),
            round(t_ll, 6),
            round(ratio_ins, 2),
        ))

    print(f"{'операция':<25} | {'n':<8} | {'list (с)':<10} | {'deque/ll (с)':<12} | {'во сколько раз'}")
    print("-" * 78)
    for op, n, t_l, t_alt, ratio in rows:
        print(f"{op:<25} | {n:<8} | {t_l:<10.6f} | {t_alt:<12.6f} | {ratio:.1f}x")

    write_csv(
        rows,
        "data/lab10/bench.csv",
        header=("operation", "n", "list", "deque/ll", "speedup"),
    )
    print("\nРезультаты сохранены в data/lab10/bench.csv")


if __name__ == "__main__":
    main()