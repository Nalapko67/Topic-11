import sys
from functools import singledispatch

sys.stdout.reconfigure(encoding="utf-8")


@singledispatch
def recipe_info(data):
    return f"Невідомий формат даних страви: {data}"


@recipe_info.register
def _(data: str):
    return f"Страва: {data}"


@recipe_info.register
def _(data: int):
    return f"Час приготування: {data} хв"


@recipe_info.register
def _(data: list):
    return f"Інгредієнти ({len(data)}): {', '.join(map(str, data))}"


def calc_calories(base_kcal: float, portions: int = 1, extra_kcal: float = 0.0) -> float:
    return round((base_kcal + extra_kcal) * portions, 2)


def parse_number(raw: str, default: float) -> float:
    cleaned = raw.strip().replace(",", ".")
    return float(cleaned) if cleaned else default


dish = input("Назва страви (str): ").strip() or "Омлет із сиром"
raw_time = input("Час приготування у хв (int): ").strip()
time_min = int(parse_number(raw_time, 15))
raw_ing = input("Інгредієнти через кому (list): ").strip()
ingredients = [x.strip() for x in raw_ing.split(",") if x.strip()] or ["яйця", "сир"]

print(recipe_info(dish))
print(recipe_info(time_min))
print(recipe_info(ingredients))

base = parse_number(input("Базові ккал на 1 порцію: "), 250.0)
raw_portions = input("Кількість порцій (Enter = 1): ").strip()
extra = parse_number(input("Додаткові ккал (Enter = 0): "), 0.0)

if raw_portions == "":
    print("Результат:", calc_calories(base))
elif extra == 0.0 and input("Вводити додаткові ккал? (так/ні): ").strip().lower() != "так":
    print("Результат:", calc_calories(base, int(parse_number(raw_portions, 1))))
else:
    print("Результат:", calc_calories(base, int(parse_number(raw_portions, 1)), extra))