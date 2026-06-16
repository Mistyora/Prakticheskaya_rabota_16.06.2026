import time
import sys

# Увеличиваем лимит рекурсии на случай тестов с большими n
sys.setrecursionlimit(2000)

# Вычисляет n-е число Фибоначчи с помощью обычной рекурсии.
def fibonacci_raw(n: int) -> int:
    """ Сложность алгоритма:
        - Временная: O(2^n) — экспоненциальный рост вызовов.
        - Пространственная: O(n) — максимальная глубина стека вызовов пропорциональна n.
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_raw(n - 1) + fibonacci_raw(n - 2)

# Вычисляет n-е число Фибоначчи с использованием мемоизации (кэша).
def fibonacci_memo(n: int, memo: dict[int, int] = None) -> int:
    """ Сложность алгоритма:
        - Временная: O(n) — каждое число от 0 до n вычисляется ровно один раз, остальные запросы берутся из кэша за O(1).
        - Пространственная: O(n) — память распределяется на стек вызовов (O(n)) и хранение словаря-кэша (O(n)).
    """
    if memo is None:
        # Инициализируем базовые случаи в словаре-кэше
        memo = {0: 0, 1: 1}

    # Если значение уже вычислялось ранее, сразу возвращаем его из памяти
    if n in memo:
        return memo[n]

    # Иначе вычисляем рекурсивно и записываем результат в кэш
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


# --- Тестирование и сравнение времени выполнения ---
if __name__ == "__main__":
    N = 35

    print(f"Тестирование для n = {N}")

    # 1. Измерение времени обычной рекурсии
    start_time = time.perf_counter()
    result_raw = fibonacci_raw(N)
    end_time = time.perf_counter()
    time_raw = end_time - start_time
    print(f"Обычная рекурсия: Результат = {result_raw}, "f"Время = {time_raw:.4f} сек.")

    # 2. Измерение времени рекурсии с мемоизацией
    start_time = time.perf_counter()
    result_memo = fibonacci_memo(N)
    end_time = time.perf_counter()
    time_memo = end_time - start_time
    print(f"С мемоизацией: Результат = {result_memo}, "f"Время = {time_memo:.7f} сек.")

    # Вывод коэффициента ускорения
    acceleration = time_raw / time_memo if time_memo > 0 else float('inf')
    print(f"Ускорение за счет мемоизации: в {acceleration:,.1f} раз(а)!")
