from typing import TypedDict  # для описания структуры словаря-товара


# описание типа записи Товар для подсказок типов
class Product(TypedDict):
    name: str
    category: str
    quantity: int


# ====================== 01
# ф-я с тремя параметрамим
def experiment_target(items, text, number):
    print(" внутри функции до изменений:")
    print(f" items={items}, id={id(items)}")  # список и его id до изменений
    print(f" text={text!r}, id={id(text)}")  # строка и id
    print(f" number={number}, id={id(number)}")  #  чисто и id

    items.append("бебебе_бябябя")
    text = text + "_new"
    number = number + 3

    print("  внутри функции ПОСЛЕ изменений:")
    print(f"    items={items}, id={id(items)}")  # список id
    print(f"    text={text!r}, id={id(text)}")
    print(f"    number={number}, id={id(number)}")


# ф-я запускает эксперимент и печатает id снаружи
def run_experiment():
    print("---01---")
    my_list = ["исходный"]  # исходный список
    my_str = "строка"  # строка
    my_num = 42  # число

    print("До вызова:")
    print(f"  items={my_list}, id={id(my_list)}")
    print(f"  text={my_str!r}, id={id(my_str)}")
    print(f"  number={my_num}, id={id(my_num)}")

    experiment_target(my_list, my_str, my_num)  # вызов ф-ии

    print("После вызова:")
    print(f"  items={my_list}, id={id(my_list)}")
    print(f"  text={my_str!r}, id={id(my_str)}")
    print(f"  number={my_num}, id={id(my_num)}")


# ====================== 02
# Практикум: Вариант 4. Склад
# Три функции без аннотаций типов
def package_weight(weight, /, count=1, *, packaging=0):
    # weight — только позиционный (до /)
    # count — позиционный или именованный
    # packaging — только именованный (после *)
    return (
        weight * count + packaging
    )  # oбщий вес = вес одного предмета * количество + вес упаковки


def total_letters(*names):
    # *names собирает произвольное число позиционных строк
    return sum(len(name) for name in names)  # сумм длины всех строк, для пустого - 0


def stock_card(code, **fields):
    # code — обязательный параметр
    # **fields собирает дополнительные именованные поля в словарь
    card = {"code": code}  # создание нового словаря с обязательным ключом "code"
    card.update(fields)  # + все дополнительные поля
    return card  # нвоая карточку складской позиции


def run_practicum_checks():
    # 9 готовых проверок из варианта 4

    # А. package_weight
    assert package_weight(2) == 2
    assert package_weight(2, 3) == 6
    assert package_weight(2, count=3, packaging=1) == 7

    # Б. total_letters
    assert total_letters() == 0
    assert total_letters("Кот") == 3
    assert total_letters("Кот", "Дом", "") == 6

    # В. stock_card
    assert stock_card("A1") == {"code": "A1"}
    assert stock_card("A1", quantity=5) == {"code": "A1", "quantity": 5}
    assert stock_card("B2", quantity=10, shelf="R3") == {
        "code": "B2",
        "quantity": 10,
        "shelf": "R3",
    }

    # 4 собственные проверки: 2 - А, Б и В - 1
    assert package_weight(3, 2) == 6
    assert package_weight(3, count=2) == 6
    assert total_letters("Привет", " мир") == 10
    assert stock_card("C3", shelf="A1", weight=12) == {
        "code": "C3",
        "shelf": "A1",
        "weight": 12,
    }

    # Два ошибочных вызова для наблюдения TypeError
    # package_weight(weight=2)
    # package_weight(2, 1, 5)


# ====================== 03
# Контракт основной функции:
# Имя: move_products
# Сигнатура: move_products(source: list[Product], destination: list[Product],
#                           categories: set[str], min_quantity: int) -> list[Product]
# Что получает: два списка товаров, множество категорий и минимальное количество.
# Что возвращает: список destination, тот же самый объект.
# Что меняет: списки source и destination по месту, словари не изменяются.
# Пример до -> после:
#   source = [a, b], destination = [c], categories = {"Периферия"}, min_quantity = 10
#   после: source == [a], destination == [c, b]
# Ошибка: в обязательной части аргументы считаются корректными.


# ====================== 04
# Основная функция: Вариант 4. Комплектование поставки
def move_products(
    source: list[Product],
    destination: list[Product],
    categories: set[str],
    min_quantity: int,
) -> list[Product]:
    """
    Перенести товары из source в destination, если их category входит в categories
    и quantity >= min_quantity. Изменяет списки по месту и возвращает destination
    """
    # временный список для товаров, которые остаются в source
    kept: list[Product] = []
    # перебор товаров исходного списка
    for product in source:
        # проверяем категорию и количество не ниже порога
        if product["category"] in categories and product["quantity"] >= min_quantity:
            # подходящий товар добавляем в конец destination
            destination.append(product)
        else:
            # неподходящий товар сохраняем для source
            kept.append(product)
    # меняем исходный список source по месту
    source[:] = kept
    # возвращаем именно переданный объект destination
    return destination


# ====================== 05
# тесты основной функции
def test_move_products_one_match() -> None:
    # 1: подходит ровно одна запись
    a: Product = {"name": "Мышь", "category": "Периферия", "quantity": 4}
    b: Product = {"name": "Клавиатура", "category": "Периферия", "quantity": 10}
    c: Product = {"name": "Монитор", "category": "Экраны", "quantity": 8}
    source: list[Product] = [a, b]
    destination: list[Product] = [c]
    result = move_products(source, destination, {"Периферия"}, 10)
    assert source == [a]
    assert destination == [c, b]
    assert result is destination


def test_move_products_several_consecutive() -> None:
    # 2: несколько подходящих записей подряд переносятся в исходном порядке
    p1: Product = {"name": "Кабель 1", "category": "Кабели", "quantity": 15}
    p2: Product = {"name": "Кабель 2", "category": "Кабели", "quantity": 10}
    p3: Product = {"name": "Мышь", "category": "Периферия", "quantity": 3}
    p4: Product = {"name": "Клавиатура", "category": "Кабели", "quantity": 20}
    source: list[Product] = [p1, p2, p3, p4]
    destination: list[Product] = []
    result = move_products(source, destination, {"Кабели"}, 10)
    assert source == [p3]
    assert destination == [p1, p2, p4]
    assert result is destination


def test_move_products_no_match() -> None:
    # 3: не подходит ни одна запись, списки остаются прежними
    p1: Product = {"name": "Мышь", "category": "Периферия", "quantity": 2}
    p2: Product = {"name": "Монитор", "category": "Экраны", "quantity": 20}
    source: list[Product] = [p1, p2]
    destination: list[Product] = []
    result = move_products(source, destination, {"Кабели"}, 5)
    assert source == [p1, p2]
    assert destination == []
    assert result is destination


def test_move_products_empty_source() -> None:
    # 4: пустой первый список ошибки нет, возвращается destination
    existing: Product = {"name": "Старый товар", "category": "Кабели", "quantity": 50}
    source: list[Product] = []
    destination: list[Product] = [existing]
    result = move_products(source, destination, {"Кабели"}, 10)
    assert source == []
    assert destination == [existing]
    assert result is destination


def test_move_products_existing_destination() -> None:
    # 5: в destination уже есть записи, проверяем сохранение и result is destination
    existing1: Product = {"name": "Старый 1", "category": "Экраны", "quantity": 5}
    existing2: Product = {"name": "Старый 2", "category": "Периферия", "quantity": 1}
    moved: Product = {"name": "Клавиатура", "category": "Периферия", "quantity": 10}
    source: list[Product] = [moved]
    destination: list[Product] = [existing1, existing2]
    result = move_products(source, destination, {"Периферия"}, 10)
    assert source == []
    assert destination == [existing1, existing2, moved]
    assert result is destination


def test_move_products_exact_threshold() -> None:
    # 6: количество равно порогу и проверка регистра категории
    exact: Product = {"name": "Кабель", "category": "Кабели", "quantity": 10}
    wrong_case: Product = {"name": "Кабель 2", "category": "кабели", "quantity": 10}
    source: list[Product] = [exact, wrong_case]
    destination: list[Product] = []
    result = move_products(source, destination, {"Кабели"}, 10)
    assert source == [wrong_case]
    assert destination == [exact]
    assert result is destination


# ====================== 06
# явный вызов эксперимента, проверок практикума и всех тестов
if __name__ == "__main__":
    run_experiment()  # 01: подготовительный эксперимент (список, строка, число + id)
    run_practicum_checks()  # 02: практикум «Склад» — 9 готовых + 4 своих assert
    test_move_products_one_match()  # Тест 1: подходит ровно одна запись
    test_move_products_several_consecutive()  # Тест 2: несколько подходящих записей подряд переносятся в исходном порядке
    test_move_products_no_match()  # Тест 3: не подходит ни одна запись списки не меняются
    test_move_products_empty_source()  # Тест 4: пустой source ошибки нет, возвращается destination
    test_move_products_existing_destination()  # Тест 5: в destination уже есть записи + проверка result is destination
    test_move_products_exact_threshold()  # Тест 6: quantity == min_quantity и проверка регистра категории
    print("Все проверки пройдены")
