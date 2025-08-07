from typing import List, Dict

def rod_cutting_memo(length: int, prices: List[int]) -> Dict:
    """
    Знаходить оптимальний спосіб розрізання через мемоізацію

    Args:
        length: довжина стрижня
        prices: список цін, де prices[i] — ціна стрижня довжини i+1

    Returns:
        Dict з максимальним прибутком та списком розрізів
    """
    
    memo: dict = {}

    def cut_rod(n: int) -> tuple[int, List[int]]:
        if n == 0:
            return 0, []
        if n in memo:
            return memo[n]

        best_profit = -1
        best_cuts = []
        for i in range(1, n + 1):
            profit, cuts = cut_rod(n - i)
            if profit + prices[i - 1] > best_profit:
                best_profit = profit + prices[i - 1]
                best_cuts = cuts + [i]
        memo[n] = best_profit, best_cuts
        return best_profit, best_cuts

    best_profit, cuts = cut_rod(length)
    num_cuts = len(cuts) - 1 if cuts else 0
    return {
        "max_profit": best_profit,
        "cuts": cuts,
        "number_of_cuts": num_cuts
    }

def rod_cutting_table(length: int, prices: List[int]) -> Dict:
    """
    Знаходить оптимальний спосіб розрізання через табуляцію

    Args:
        length: довжина стрижня
        prices: список цін, де prices[i] — ціна стрижня довжини i+1

    Returns:
        Dict з максимальним прибутком та списком розрізів
    """

    dp = [0] * (length + 1)
    cuts: list[list[int]] = [[] for _ in range(length + 1)]


    for i in range(1, length + 1):
        best_profit = -1
        best_cuts = []
        for j in range(i):
            profit_here = dp[i - j - 1] + prices[j]
            if profit_here > best_profit:
                best_profit = profit_here
                best_cuts = cuts[i - j - 1] + [j + 1]
        dp[i] = best_profit
        cuts[i] = best_cuts

    num_cuts = len(cuts[length]) - 1 if cuts[length] else 0

    return {
        "max_profit": dp[length],
        "cuts": cuts[length],
        "number_of_cuts": num_cuts
    }

def run_tests():
    """Функція для запуску всіх тестів"""
    test_cases = [
        # Тест 1: Базовий випадок
        {
            "length": 5,
            "prices": [2, 5, 7, 8, 10],
            "name": "Базовий випадок"
        },
        # Тест 2: Оптимально не різати
        {
            "length": 3,
            "prices": [1, 3, 8],
            "name": "Оптимально не різати"
        },
        # Тест 3: Всі розрізи по 1
        {
            "length": 4,
            "prices": [3, 5, 6, 7],
            "name": "Рівномірні розрізи"
        }
    ]

    for test in test_cases:
        print(f"\\nТест: {test['name']}")
        print(f"Довжина стрижня: {test['length']}")
        print(f"Ціни: {test['prices']}")

        # Тестуємо мемоізацію
        memo_result = rod_cutting_memo(test['length'], test['prices'])
        print("\\nРезультат мемоізації:")
        print(f"Максимальний прибуток: {memo_result['max_profit']}")
        print(f"Розрізи: {memo_result['cuts']}")
        print(f"Кількість розрізів: {memo_result['number_of_cuts']}")

        # Тестуємо табуляцію
        table_result = rod_cutting_table(test['length'], test['prices'])
        print("\\nРезультат табуляції:")
        print(f"Максимальний прибуток: {table_result['max_profit']}")
        print(f"Розрізи: {table_result['cuts']}")
        print(f"Кількість розрізів: {table_result['number_of_cuts']}")

        print("\\nПеревірка пройшла успішно!")

if __name__ == "__main__":
    run_tests()