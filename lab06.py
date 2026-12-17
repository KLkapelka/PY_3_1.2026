import sys


# fmt: off
# =================== 01
# Подготовительный эксперимент: кому принадлежит список
class DraftComputer:
    # один общий список для всех экземпляров
    components: list[str] = [] # один общий список для всех экземпляров # noqa: RUF012

    def __init__(self, name):
        self.name = name # имя компьютера


class DraftComputerFixed:
    def __init__(self, name):
        self.name = name # личное имя экземпляра
        self.components: list[str] = [] # личный пустой список в каждом экземпляре

    def add_component(self, component):
        self.components.append(component) # метод добавляет деталь именно в список этого экземпляра


def run_prep_experiment():
    print("Подготовительный эксперимент") # заголовок
    print("--- DraftComputer (общий список класса) ---")  # подпись блока с ошибкой
    first = DraftComputer("Учебный ПК") # первый экземпляр
    second = DraftComputer("Сервер") # второй экземпляр
    first.components.append("SSD") # + деталь
    print(first.components) # вывод: видно ли изменение в первом
    print(second.components)  # вывод: видно ли изменение во втором
    print(first.components is second.components) # итог: одно и тоже

    print("\n--- DraftComputerFixed (свой список в __init__) ---") # подпись блока с исправленным классом
    first_fixed = DraftComputerFixed("Учебный ПК") # первый исправленный экземпляр со своим списком
    second_fixed = DraftComputerFixed("Сервер") # второй исправленный экземпляр со своим списком
    first_fixed.add_component("SSD")
    print(first_fixed.components)
    print(second_fixed.components)
    print(first_fixed.components is second_fixed.components) # проверка независимости ссылок. False

    print("\n--- alias = first_fixed ---") # подпись блока с двумя именами одного объекта
    alias = first_fixed  # создаём второе имя на тот же объект
    alias.add_component("HDD") # смена объекта через имя alias
    print("first_fixed:", first_fixed.components) # изменение видно
    print("second_fixed:", second_fixed.components) # second_fixed  не изменился
    print("alias is first_fixed:", alias is first_fixed) # один и тот же объект


# =================== 02
# Практикум: экземпляр, метод и состояние
def run_practicum_observations():
    print("\n02: Практикум")

    print("--- 1. Эквивалентность вызовов метода ---") # заголовок
    obj1 = DraftComputerFixed("ПК-1") # первый экземпляр для обычного вызова через объект
    obj2 = DraftComputerFixed("ПК-2") # второй экземпляр для вызова через класс
    obj1.add_component("SSD") # вызов метода через экземпляр
    DraftComputerFixed.add_component(obj2, "SSD")  # вызов через класс
    print("obj1.add_component:", obj1.components) # результат первого способа
    print("DraftComputerFixed.add_component:", obj2.components) # результат второго

    print("\n--- 2. __dict__ и новый атрибут room ---") # заголовок второго
    print("obj1.__dict__ до:", obj1.__dict__) # атрибуты первого объекта до добавления room
    obj1.room = "204" # динамически добавляем новый атрибут только первому экземпляру
    print("obj1.__dict__ после:", obj1.__dict__) # room появился в __dict__ первого объекта
    print("obj2.__dict__:", obj2.__dict__) # у второго объекта room не появился
    print("hasattr(obj2, 'room'):", hasattr(obj2, "room")) # явная проверка

    print("\n--- 3. Сохранённая ссылка saved ---") # заголовок 3
    saved = obj1.components # сохраняем не копию
    obj1.add_component("GPU") # меняем список через метод объекта
    print("saved после add_component:", saved) # saved изменился вместе с объектом
    saved.append("Вручную") # меняем список напрямую через сохранённую ссылку
    print("obj1.components после saved.append:", obj1.components) # изменения отразились в объекте


# =================== 03–04
# Контракт и класс Computer (Вариант 4)
class Computer:
    """
    Компьютер с именем, объёмом памяти и списком комплектующих.
    Поддерживает валидацию памяти и компонентов, снимок списка в виде кортежа,
    доступ по индексу, длину и строковое представление.
    """
    # создаёт объект и задаёт начальное состояние по контракту
    def __init__(self, name: str, memory_gb: int) -> None:
        self.name = self._normalize_name(name) # проверяем и очищаем имя от пробелов при создании
        self._memory_gb = self._validate_memory(memory_gb) # валидируем память той же функцией
        self._components: list[str] = [] # личный внутренний список компонентов

    # статический метод. помощник для нормализации и проверки имени
    @staticmethod
    def _normalize_name(name: str) -> str:
        if not isinstance(name, str): # проверяем тип аргумента
            raise TypeError("Имя компьютера должно быть строкой")
        normalized = name.strip() # удаляем крайние пробелы
        if not normalized: # если после strip() строка пустая
            raise ValueError("Имя компьютера не может быть пустым")
        return normalized

    # проверяет тип и значение объёма памяти
    @staticmethod
    def _validate_memory(value: int) -> int:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Объём памяти должен быть целым числом")
        if value <= 0:
            raise ValueError("Объём памяти должен быть положительным")
        return value

    # нормализует и валидирует строку компонента
    @staticmethod
    def _normalize_component(component: str) -> str:
        if not isinstance(component, str): # сначала проверяем тип
            raise TypeError("Компонент должен быть строкой")
        normalized = component.strip() # убираем крайние пробелы
        if not normalized:
            raise ValueError("Название компонента не может быть пустым")
        return normalized

    # свойство
    # для чтения объёма памяти
    @property
    def memory_gb(self) -> int:
        return self._memory_gb # отдаём значение защищённого внутреннего атрибута

    # сеттер
    # вызывается при pc.memory_gb = ...
    @memory_gb.setter
    def memory_gb(self, value: int) -> None:
        self._memory_gb = self._validate_memory(value) # проверяем до присваивания; при ошибке старое значение сохраняется

    # для получения состава компонентов
    @property
    def components(self) -> tuple[str, ...]:
        return tuple(self._components) # возвращаем неизменяемый кортеж-снимок, чтобы нельзя было менять список напрямую

    # публичный метод обычного добавления компонента
    def add_component(self, component: str) -> None:
        normalized = self._normalize_component(component) # проверяем и нормализуем; при ошибке - не меняется
        self._components.append(normalized)  # добавляем в конец внутреннего списка

    # метод варианта 4: добавление без повтора, возвращает признак добавления
    def add_unique_component(self, component: str) -> bool:
        """
        Добавляет компонент, если его названия ещё нет в списке.
        Возвращает True при добавлении и False, если компонент уже есть.
        """
        normalized = self._normalize_component(component) # та же валидация и нормализация, что и в add_component
        if normalized in self._components: # в наличии?
            return False
        self._components.append(normalized) # уникальный компонент добавляем в конец
        return True

    # специальный метод: представление для print() и str()
    def __str__(self) -> str:
        return (
            f"{self.name}: {self.memory_gb} ГБ, " # имя и объём памяти
            f"компонентов: {len(self)}" # количество компонентов через len(self)
        )

    # специальный метод: поддержка len(computer)
    def __len__(self) -> int:
        return len(self._components) # длина = количество компонентов в внутреннем списке

    # специальный метод: поддержка индексации computer[i]
    def __getitem__(self, index: int) -> str:
        return self._components[index]


# =================== 06
# Тесты 8 общих + 2 по варианту 4

# тест 1: создание объекта и нормализа
def test_01_creation_and_normalization() -> None:
    pc = Computer("  Учебный ПК  ", 16)  # создаём ПК с лишними пробелами в имени
    assert pc.name == "Учебный ПК"  # проверяем, что имя очищено через strip()
    assert pc.memory_gb == 16  # проверяем, что память сохранилась
    assert pc.components == ()  # проверяем, что снимок компонентов изначально пустой кортеж
    assert len(pc) == 0  # проверяем, что длина объекта равна нулю

# тест 2: независимость двух экземпляров класса
def test_02_instance_independence() -> None:
    first = Computer("ПК-1", 8)  # создаём первый экземпляр
    second = Computer("ПК-2", 8)  # создаём второй экземпляр
    first.add_component("SSD")  # добавляем компонент только первому
    assert first.components == ("SSD",)  # у первого компонент появился
    assert second.components == ()  # у второго список остался пустым
    assert len(second) == 0  # длина второго не изменилась

# тест 3: добавление, нормализация, повторы и неизменность снимка
def test_03_add_and_snapshot() -> None:
    pc = Computer("ПК", 16)  # создаём объект
    saved = pc.components  # сохраняем снимок кортеж до изменений
    pc.add_component(" SSD ")  # добавляем компонент с пробелами
    pc.add_component("GPU")  # добавляем второй компонент
    pc.add_component("SSD")  # добавляем повтор
    assert pc.components == ("SSD", "GPU", "SSD")  # проверяем порядок, нормализацию и сохранение повторов
    assert saved == ()  # проверяем, что ранее сохранённый кортеж не изменился
    assert len(pc) == 3  # проверяем, что длина учитывает повторы

# тест 4: __str__, __len__ и индексация с обработкой IndexError
def test_04_str_len_indices() -> None:
    pc = Computer("Учебный ПК", 16)  # создаём объект
    pc.add_component("SSD")  # первый компонент
    pc.add_component("GPU")  # второй компонент
    assert str(pc) == "Учебный ПК: 16 ГБ, компонентов: 2"  # точное соответствие строковому формату контракта
    assert len(pc) == 2  # длина равна количеству компонентов
    assert pc[0] == "SSD"  # положительный индекс 0
    assert pc[-1] == "GPU"  # отрицательный индекс -1 (последний)
    assert pc[-2] == "SSD"  # отрицательный индекс -2 (предпоследний)

    try:  # проверяем выход за границу по положительному индексу
        _ = pc[2]  # обращение за пределы длины (индексы 0 и 1)
    except IndexError:  # ожидаем IndexError
        pass  # ошибка ожидаемая
    else:  # если ошибка не возникла
        raise AssertionError("Ожидалось IndexError для pc[2]")  # проваливаем тест вручную

    try:  # проверяем выход за границу по отрицательному индексу
        _ = pc[-3]  # -3 меньше допустимого -2
    except IndexError:  # ожидаем IndexError
        pass  # всё верно
    else:  # если ошибки не было
        raise AssertionError("Ожидалось IndexError для pc[-3]")  # сообщаем об ошибке

    empty = Computer("Пустой", 4)  # создаём объект без компонентов
    try:  # проверяем индексацию пустого объекта
        _ = empty[0]  # любого индекса быть не должно
    except IndexError:  # ожидаем IndexError
        pass  # корректно
    else:  # если ошибки не возникло
        raise AssertionError("Ожидалось IndexError для пустого объекта")  # проваливаем тест

# тест 5: корректное изменение памяти через сеттер
def test_05_valid_memory_change() -> None:
    pc = Computer("Сервер", 32)  # создаём сервер с памятью 32 ГБ
    pc.memory_gb = 64  # присваиваем новое положительное целое
    assert pc.memory_gb == 64  # проверяем, что значение обновилось

# тест 6: ошибочные значения памяти в сеттере и конструкторе
def test_06_invalid_memory() -> None:
    pc = Computer("Сервер", 32)  # исходный объект

    try:  # проверяем сеттер на ноль
        pc.memory_gb = 0  # 0 недопустим
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если исключения не было
        raise AssertionError("Ожидалось ValueError для 0")  # проваливаем тест
    assert pc.memory_gb == 32  # состояние сохранилось при ошибке

    try:  # проверяем сеттер на отрицательное число
        pc.memory_gb = -5  # отрицательное недопустимо
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось ValueError для -5")  # проваливаем тест
    assert pc.memory_gb == 32  # прежнее значение на месте

    # намеренно неверный тип
    try:  # проверяем сеттер на строку
        pc.memory_gb = "64"  # type: ignore[assignment]
    except TypeError:  # ожидаем TypeError для неверного типа
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось TypeError для строки")  # проваливаем тест
    assert pc.memory_gb == 32  # состояние не изменилось

    try:  # проверяем сеттер на bool, True подтип int
        pc.memory_gb = True  # bool не принимается отдельной проверкой
    except TypeError:  # ожидаем TypeError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось TypeError для True")  # проваливаем тест
    assert pc.memory_gb == 32  # состояние сохранено

    try:  # проверяем конструктор на ноль
        Computer("ПК", 0)  # конструктор должен применять те же правила
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось ValueError в конструкторе для 0")  # проваливаем тест

    try:  # проверяем конструктор на отрицательное значение
        Computer("ПК", -1)  # отрицательное недопустимо
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось ValueError в конструкторе для -1")  # проваливаем тест

    # намеренно неверный тип
    try:  # проверяем конструктор на строку
        Computer("ПК", "16")  # type: ignore[arg-type]
    except TypeError:  # ожидаем TypeError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось TypeError в конструкторе для строки")  # проваливаем тест

    try:  # проверяем конструктор на bool
        Computer("ПК", True)  # True не должен приниматься как 1
    except TypeError:  # ожидаем TypeError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось TypeError в конструкторе для True")  # проваливаем тест


# тест 7: ошибочные строки в имени и компонентах
def test_07_invalid_strings() -> None:
    try:  # проверяем пустое имя
        Computer("", 8)  # пустая строка недопустима
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось ValueError для пустого имени")  # проваливаем тест

    try:  # проверяем имя из одних пробелов
        Computer("   ", 8)  # после strip() станет пустым
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось ValueError для имени из пробелов")  # проваливаем тест

    try:  # проверяем нестроковое имя
        Computer(123, 8)  # type: ignore[arg-type]  # намеренно неверный тип
    except TypeError:  # ожидаем TypeError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось TypeError для нестрокового имени")  # проваливаем тест

    pc = Computer("ПК", 8)  # создаём объект для проверки компонентов
    pc.add_component("SSD")  # добавляем один валидный компонент
    before = pc.components  # фиксируем снимок состояния до ошибочных добавлений

    try:  # проверяем пустой компонент
        pc.add_component("")  # пустая строка недопустима
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось ValueError для пустого компонента")  # проваливаем тест
    assert pc.components == before  # список не изменился после ошибки

    try:  # проверяем компонент из пробелов
        pc.add_component("   ")  # после strip() пусто
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось ValueError для пробельного компонента")  # проваливаем тест
    assert pc.components == before  # список по-прежнему не изменился

    # намеренно неверный тип
    try:  # проверяем нестроковый компонент
        pc.add_component(123)  # type: ignore[arg-type]
    except TypeError:  # ожидаем TypeError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось TypeError для нестрокового компонента")  # проваливаем тест
    assert pc.components == before  # состояние сохранилось

# тест 8: свойство components только для чтения
def test_08_components_readonly() -> None:
    pc = Computer("ПК", 8)  # создаём объект
    pc.add_component("SSD")  # добавляем компонент
    before = pc.components  # сохраняем снимок состояния

    # намеренная запись в readonly-свойство
    try:  # пытаемся присвоить значение свойству без сеттера
        pc.components = ("HDD",)  # type: ignore[misc]
    except AttributeError:  # ожидаем AttributeError
        pass  # верно
    else:  # если запись прошла
        raise AssertionError("Ожидалось AttributeError при записи components")  # проваливаем тест
    assert pc.components == before  # состав компонентов сохранился

# тест 9 (вариант 4): основной случай add_unique_component
def test_09_variant_main_case() -> None:
    pc = Computer("ПК", 16)  # создаём объект
    pc.add_component("SSD")  # добавляем SSD обычным методом
    pc.add_component("GPU")  # добавляем GPU обычным методом

    assert pc.add_unique_component(" SSD ") is False  # повтор с пробелами нормализуется в SSD и отклоняется
    assert pc.components == ("SSD", "GPU")  # состояние не изменилось

    assert pc.add_unique_component("Wi-Fi") is True  # новый компонент добавляется и возвращает True
    assert pc.components == ("SSD", "GPU", "Wi-Fi")  # добавлен в конец

    pc.add_component("SSD")  # обычный метод создаёт повтор
    assert pc.add_unique_component("SSD") is False  # уникальный метод видит повтор и возвращает False
    assert pc.components == ("SSD", "GPU", "Wi-Fi", "SSD")  # существующие повторы не удаляются

# тест 10 (вариант 4): особые случаи add_unique_component
def test_10_variant_edge_cases() -> None:
    empty = Computer("Пустой", 4)  # создаём пустой компьютер
    assert empty.add_unique_component(" SSD ") is True  # нормализация и добавление в пустой список
    assert empty.components == ("SSD",)  # компонент сохранён очищенным
    assert empty.add_unique_component("SSD") is False  # повторный вызов с тем же названием отклонён
    assert empty.components == ("SSD",)  # состояние не изменилось

    before = empty.components  # фиксируем состояние перед ошибочными вызовами

    # намеренно неверный тип
    try:  # проверяем нестроковый аргумент
        empty.add_unique_component(123)  # type: ignore[arg-type]
    except TypeError:  # ожидаем TypeError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось TypeError для нестрокового аргумента")  # проваливаем тест
    assert empty.components == before  # состояние сохранено после ошибки

    try:  # проверяем пустую строку/пробелы
        empty.add_unique_component("   ")  # после strip() пустая строка
    except ValueError:  # ожидаем ValueError
        pass  # верно
    else:  # если не сработало
        raise AssertionError("Ожидалось ValueError для пустой строки")  # проваливаем тест
    assert empty.components == before  # состояние сохранено после ошибки

# =================== 07
# Эксперимент: обычный объект и __slots__

# обычный класс без __slots__: экземпляр хранит атрибуты в __dict__
class RegularPoint:
    def __init__(self, x, y): # конструктор обычной точки
        self.x = x # сохраняем x как обычный атрибут экземпляра. попадёт в __dict__
        self.y = y # сохраняем y как обычный атрибут экземпляра

# класс с __slots__: фиксированный набор атрибутов без __dict__
class SlottedPoint:
    __slots__ = ("x", "y") # разрешаем только атрибуты x и y; новые динамические атрибуты запрещены

    def __init__(self, x, y): # конструктор слотированной точки
        self.x = x # записываем в слот x. словарь экземпляра не создаётся
        self.y = y # записываем в слот y

# функция эксперимента, чтобы вызвать её отдельно и не прерывать файл при ошибках
def run_slots_experiment():
    print("\n=== 07: Эксперимент с __slots__ ===") # заголовок эксперимента в выводе
    rp = RegularPoint(1, 2) # создаём обычный объект
    sp = SlottedPoint(1, 2) # создаём объект с __slots__

    # 1. Изменение существующего атрибута x
    rp.x = 10 # меняем существующий атрибут обычного объекта
    sp.x = 10 # меняем существующий слот
    print("1. Изменение x: rp.x =", rp.x, ", sp.x =", sp.x) # оба класса позволяют менять x

    # 2. Присвоение нового атрибута xx
    rp.xx = 100 # динамически добавляем новый атрибут обычному объекту
    print("2. RegularPoint.xx =", rp.xx) # новый атрибут появился
    try: #  можно ли добавить новый атрибут в объект с __slots__?
        sp.xx = 100 # попытка присвоить атрибут, которого нет в __slots__
    except AttributeError as err:  # ожидаем AttributeError из-за ограничения __slots__
        print("2. SlottedPoint.xx -> AttributeError:", err)
    else:
        print("2. Ошибки не было")

    # 3. Наличие __dict__
    print("3. hasattr(rp, '__dict__'):", hasattr(rp, "__dict__"))  # у обычного объекта есть словарь атрибутов
    print("3. hasattr(sp, '__dict__'):", hasattr(sp, "__dict__")) # у объекта с __slots__ словаря нет

    # 4. Запись строки в x (без проверки типов)
    rp.x = "строка"  # __slots__ не проверяет типы значений: обычному объекту можно записать строку
    sp.x = "строка"  # слотированному объекту тоже можно записать строку — ограничение только по именам атрибутов
    print("4. Запись строки в x: rp.x =", rp.x, ", sp.x =", sp.x)  # показываем, что типы значений не контролируются

    # 5. sys.getsizeof
    print("5. getsizeof(rp):", sys.getsizeof(rp)) # размер самого обычного объекта
    print("5. getsizeof(sp):", sys.getsizeof(sp)) # размер слотированного объекта
    print("5. getsizeof(rp.__dict__):", sys.getsizeof(rp.__dict__)) # размер словаря обычного объекта
    print("Python:", sys.version) # фиксируем версию Python


# =================== 06
if __name__ == "__main__":
    run_prep_experiment()  # запускаем подготовительный эксперимент из раздела 1
    run_practicum_observations()  # запускаем три наблюдения практикума из раздела 2

    test_01_creation_and_normalization()  # тест 1: создание объекта и нормализация имени/памяти
    test_02_instance_independence()  # тест 2: независимость двух экземпляров
    test_03_add_and_snapshot()  # тест 3: добавление, нормализация, повторы и неизменность снимка components
    test_04_str_len_indices()  # тест 4: __str__, __len__, __getitem__
    test_05_valid_memory_change()  # тест 5: корректное изменение memory_gb через сеттер
    test_06_invalid_memory()  # тест 6: ошибочные значения памяти в сеттере и конструкторе
    test_07_invalid_strings()  # тест 7: ошибочные строки в имени и компонентах + сохранение состояния
    test_08_components_readonly()  # тест 8: свойство components только для чтения
    test_09_variant_main_case()  # тест 9 (вариант 4): основной случай add_unique_component
    test_10_variant_edge_cases()  # тест 10 (вариант 4): особые случаи и ошибки add_unique_component
    print("\nВсе 10 тестов пройдены")


# fmt: on
