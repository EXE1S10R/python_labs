import csv
from pathlib import Path
from src.lab04.io_txt_csv import ensure_parent_dir
from src.lab08.models import STUDENT_FIELDS, student_from_dict, student_to_dict, update_student as update_student_rec


def ensure_storage(path: str | Path) -> None:
    '''Создает CSV-файл с заголовком STUDENT_FIELDS, если файл еще не существует.

    Args:
        path: Путь к CSV-файлу хранилища

    Returns:
        None
    '''
    file_path = Path(path)
    if not file_path.exists():
        ensure_parent_dir(file_path)
        with file_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(STUDENT_FIELDS)


def load_students(path: str | Path) -> list[dict]:
    '''Читает и валидирует все записи студентов из CSV-файла.

    Args:
        path: Путь к CSV-файлу хранилища

    Returns:
        Список провалидированных словарей-записей студентов

    Raises:
        FileNotFoundError: Если файл не найден
        ValueError: 
            В CSV-файле отсутствует строка-заголовок
            Неверный заголовок CSV
            Лишние столбцы в CSV
            Отсутствует значение 'gpa'
            'gpa' должно быть числом
    '''
    file_path = Path(path)
    with file_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            raise ValueError("В CSV-файле отсутствует строка-заголовок")

        if len(reader.fieldnames) != len(STUDENT_FIELDS) or set(reader.fieldnames) != set(STUDENT_FIELDS):
            raise ValueError(f"Неверный заголовок CSV.")

        students = []
        for idx, row in enumerate(reader, start=1):
            line_num = idx + 1
            if None in row:
                raise ValueError(f"Строка {line_num}: лишние столбцы в CSV")

            raw_gpa = row.get("gpa")
            if raw_gpa is None or not str(raw_gpa).strip():
                raise ValueError(
                    f"Строка {line_num}: отсутствует значение 'gpa'")

            try:
                row["gpa"] = float(raw_gpa)
            except ValueError:
                raise ValueError(
                    f"Строка {line_num}: 'gpa' должно быть числом")

            try:
                students.append(student_from_dict(row))
            except ValueError as e:
                raise ValueError(f"Строка {line_num}: {e}") from e

    return students


def save_students(path: str | Path, students: list[dict]) -> None:
    '''Перезаписывает CSV-файл переданным списком записей студентов.

    Args:
        path: Путь к CSV-файлу хранилища
        students: Список словарей-записей студентов

    Returns:
        None

    Raises:
        ValueError: 
            Ожидался список записей студентов
            Ошибка при сохранении записи
    '''
    if not isinstance(students, (list, tuple)):
        raise ValueError("Ожидался список записей студентов")

    validated_rows = []
    for i, student in enumerate(students):
        try:
            validated_rows.append(student_to_dict(student))
        except ValueError as e:
            raise ValueError(
                f"Ошибка при сохранении записи {i + 1}: {e}") from e

    file_path = Path(path)
    ensure_parent_dir(file_path)

    with file_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(validated_rows)


def add_student(path: str | Path, student: dict) -> None:
    '''Валидирует запись студента и добавляет её в CSV-хранилище.

    Args:
        path: Путь к CSV-файлу хранилища
        student: Словарь-запись студента

    Returns:
        None

    Raises:
        ValueError: 
            Невалидная запись
            Студент с ФИО уже существует
    '''
    new_student = student_to_dict(student)
    ensure_storage(path)
    students = load_students(path)

    if any(s["fio"] == new_student["fio"] for s in students):
        raise ValueError(
            f"Студент с ФИО '{new_student['fio']}' уже существует")

    students.append(new_student)
    save_students(path, students)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    '''Возвращает список всех студентов из хранилища с опциональной сортировкой.

    Args:
        path: Путь к CSV-файлу хранилища
        sort_by: Поле сортировки ('fio', 'gpa' или None). Defaults: None

    Returns:
        Список словарей-записей студентов

    Raises:
        FileNotFoundError
        ValueError: Неизвестный параметр сортировки
    '''
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"Неизвестный параметр сортировки")

    students = load_students(path)

    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"].casefold())
    if sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])
    return students


def find_students(path: str | Path, substr: str) -> list[dict]:
    '''Ищет студентов по подстроке в ФИО без учета регистра.

    Args:
        path: Путь к CSV-файлу хранилища
        substr: Подстрока для поиска в ФИО

    Returns:
        Список найденных записей студентов

    Raises:
        FileNotFoundError
        ValueError: Подстрока поиска должна быть строкой
    '''
    if not isinstance(substr, str):
        raise ValueError("Подстрока поиска должна быть строкой")

    query = substr.casefold()
    students = load_students(path)
    return [s for s in students if query in s["fio"].casefold()]


def remove_student(path: str | Path, fio: str) -> int:
    '''Удаляет все записи студентов с точным совпадением ФИО.

    Args:
        path: Путь к CSV-файлу хранилища
        fio: ФИО студента для удаления

    Returns:
        Количество удаленных записей

    Raises:
        FileNotFoundError
        ValueError: ФИО должно быть непустой строкой
    '''
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("ФИО должно быть непустой строкой")

    target_fio = fio.strip()
    students = load_students(path)
    remaining = [s for s in students if s["fio"] != target_fio]
    removed_count = len(students) - len(remaining)

    if removed_count > 0:
        save_students(path, remaining)

    return removed_count


def update_student(path: str | Path, fio: str, **fields) -> bool:
    '''Обновляет поля первой найденной записи с указанным ФИО.

    Args:
        path: Путь к CSV-файлу хранилища
        fio: ФИО студента для поиска
        **fields: Поля и новые значения для обновления

    Returns:
        True, если запись найдена и обновлена, иначе False

    Raises:
        FileNotFoundError
        KeyError: Неизвестное поле записи Student
        ValueError: ФИО должно быть непустой строкой
    '''
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("ФИО должно быть непустой строкой")

    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле записи Student: '{key}'")

    target_fio = fio.strip()
    students = load_students(path)

    for i, student in enumerate(students):
        if student["fio"] == target_fio:
            students[i] = update_student_rec(student, **fields)
            save_students(path, students)
            return True

    return False


def stats(path: str | Path) -> dict:
    '''★ Собирает статистику по студентам из CSV-хранилища.

    Args:
        path: Путь к CSV-файлу хранилища

    Returns:
        Словарь со статистикой (count, min_gpa, max_gpa, avg_gpa, groups, top_5_students)

    Raises:
        FileNotFoundError
        ValueError
    '''
    students = load_students(path)

    if not students:
        return {
            "count": 0,
            "min_gpa": None,
            "max_gpa": None,
            "avg_gpa": None,
            "groups": {},
            "top_5_students": [],
        }

    gpas = [s["gpa"] for s in students]
    groups: dict[str, int] = {}
    for s in students:
        grp = s["group"]
        groups[grp] = groups.get(grp, 0) + 1

    top_students = sorted(students, key=lambda s: (-s["gpa"], s["fio"]))[:5]

    return {
        "count": len(students),
        "min_gpa": min(gpas),
        "max_gpa": max(gpas),
        "avg_gpa": sum(gpas) / len(gpas),
        "groups": groups,
        "top_5_students": [
            {"fio": s["fio"], "gpa": s["gpa"]} for s in top_students
        ],
    }
