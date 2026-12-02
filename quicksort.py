import random
import sys
import time

# Збільшуємо ліміт рекурсії для безпечної обробки великих масивів
sys.setrecursionlimit(200_000)


def quick_sort(arr: list, ascending: bool = True) -> list:
  arr_copy = arr.copy()  # Створюємо копію, щоб не змінювати оригінал
  _quick_sort_recursive(arr_copy, 0, len(arr_copy) - 1, ascending)
  return arr_copy


def _quick_sort_recursive(arr: list, low: int, high: int, ascending: bool):
  """Рекурсивна функція сортування."""
  if low < high:
    # Отримуємо індекс опорного елемента (півоти) після партиціонування
    pi = _partition(arr, low, high, ascending)

    # Рекурсивно сортуємо ліву та праву частини
    _quick_sort_recursive(arr, low, pi - 1, ascending)
    _quick_sort_recursive(arr, pi + 1, high, ascending)


def _partition(arr: list, low: int, high: int, ascending: bool) -> int:
  """Партиціонування масиву in-place (на місці)."""
  # Оптимізація: випадковий вибір півоти та обмін з останнім елементом
  pivot_idx = random.randint(low, high)
  arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]

  pivot = arr[high]
  i = low - 1

  for j in range(low, high):
    # Перевірка умови залежно від напрямку (за зростанням чи спаданням)
    condition = (arr[j] <= pivot) if ascending else (arr[j] >= pivot)

    if condition:
      i += 1
      arr[i], arr[j] = arr[j], arr[i]

  # Ставимо півоту на її підсумкову позицію
  arr[i + 1], arr[high] = arr[high], arr[i + 1]
  return i + 1


def is_sorted(arr: list, ascending: bool = True) -> bool:
  """Перевіряє, чи масив правильно відсортований."""
  for i in range(len(arr) - 1):
    if ascending:
      if arr[i] > arr[i + 1]:
        return False
    else:
      if arr[i] < arr[i + 1]:
        return False
  return True


# --- Блок тестування та вимірювання швидкодії ---
def run_tests():
  sizes = [1_000, 10_000, 100_000]

  print(
      f"{'Розмір масиву':<15} | {'Напрямок':<15} | {'Час (мс)':<12} |"
      f" {'Перевірка is_sorted'}"
  )
  print("-" * 65)

  for size in sizes:
    data = [random.uniform(-10000.0, 10000.0) for _ in range(size)]

    for ascending in [True, False]:
      direction_str = "Зростання" if ascending else "Спадання"

      start = time.perf_counter()
      sorted_data = quick_sort(data, ascending=ascending)
      end = time.perf_counter()

      elapsed_ms = (end - start) * 1000.0
      check_passed = is_sorted(sorted_data, ascending=ascending)

      print(
          f"{size:<15,} | {direction_str:<15} | {elapsed_ms:<12.2f} |"
          f" {check_passed}"
      )


if __name__ == "__main__":
  run_tests()
