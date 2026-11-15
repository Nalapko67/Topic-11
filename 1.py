import sys
from functools import singledispatch

sys.stdout.reconfigure(encoding="utf-8")


@singledispatch
def process_data(data):
  return f"Загальний обробник для невідомого типу: {data}"


@process_data.register
def _(data: int):
  return f"Оброблено ціле число: квадрат = {data ** 2}"


@process_data.register
def _(data: str):
  return f"Оброблено рядок: довжина = {len(data)}"


@process_data.register
def _(data: list):
  return f"Оброблено список: сума = {sum(data) if all(isinstance(x, (int, float)) for x in data) else 'не числові дані'}"


print(process_data(10))
print(process_data("Кулінарія"))
print(process_data([5, 10, 15]))


def calculate_area(a, b=None):
  if b is None:
    return f"Площа квадрата: {a ** 2}"
  else:
    return f"Площа прямокутника: {a * b}"


print(calculate_area(5))
print(calculate_area(4, 6))