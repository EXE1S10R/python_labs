import argparse
import sys
from src.lab08.models import format_student, make_student
from src.lab09.group import add_student, find_students, list_students, remove_student, update_student, stats


def main():
    try:
        parser = argparse.ArgumentParser(description="CLI-утилита для работы с базой студентов (CSV)")
        parser.add_argument("--db", default="data/lab09/students.csv", help="Путь к CSV-файлу хранилища (по умолчанию data/lab09/students.csv)")

        subparsers = parser.add_subparsers(dest="command", required=True)

        p_add = subparsers.add_parser("add", help="Добавить нового студента")
        p_add.add_argument("--fio", required=True, help="ФИО студента")
        p_add.add_argument("--birthdate", required=True, help="Дата рождения (YYYY-MM-DD)")
        p_add.add_argument("--group", required=True, help="Учебная группа")
        p_add.add_argument("--gpa", required=True, type=float, help="Средний балл (0..5)")

        p_list = subparsers.add_parser("list", help="Вывести список студентов")
        p_list.add_argument("--sort", choices=["fio", "gpa"], default=None, help="Поле сортировки: fio или gpa")

        p_find = subparsers.add_parser("find", help="Найти студентов по подстроке в ФИО")
        p_find.add_argument("--q", required=True, help="Подстрока для поиска")

        p_remove = subparsers.add_parser("remove", help="Удалить студентов по точному ФИО")
        p_remove.add_argument("--fio", required=True, help="ФИО студента для удаления")

        p_update = subparsers.add_parser("update", help="Обновить поля существующей записи")
        p_update.add_argument("--fio", required=True, help="ФИО студента для поиска")
        p_update.add_argument("--gpa", type=float, default=None, help="Новый GPA")
        p_update.add_argument("--group", default=None, help="Новая группа")
        p_update.add_argument("--birthdate", default=None, help="Новая дата рождения")

        subparsers.add_parser("stats", help="Показать статистику по студентам")
        
        args = parser.parse_args()

        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Добавлен: {format_student(student)}")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("Список студентов пуст.")
            else:
                for student in students:
                    print(format_student(student))

        elif args.command == "find":
            found = find_students(args.db, args.q)
            if not found:
                print("Студенты не найдены.")
            else:
                for student in found:
                    print(format_student(student))

        elif args.command == "remove":
            removed_count = remove_student(args.db, args.fio)
            print(f"Удалено записей: {removed_count}")

        elif args.command == "update":
            fields = {}
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate

            if not fields:
                raise ValueError("Укажите хотя бы одно поле для обновления")

            updated = update_student(args.db, args.fio, **fields)
            if updated:
                print(f"Запись студента '{args.fio}' обновлена.")
            else:
                print(f"Студент '{args.fio}' не найден.")

        elif args.command == "stats":
            info = stats(args.db)
            print(f"Всего студентов: {info['count']}")
            if info["count"] == 0:
                return
            print("GPA")
            print(f"min: {info['min_gpa']:.2f} \nmax: {info['max_gpa']:.2f} \navg: {info['avg_gpa']:.2f}")
           
            print("\nПо группам:")
            for grp, cnt in info["groups"].items():
                print(f"  {grp}: {cnt}")

            print("\nТоп-5 студентов:")
            for i, st in enumerate(info["top_5_students"], start=1):
                print(f"  {i}. {st['fio']} — {st['gpa']:.2f}")

    except (ValueError, KeyError, FileNotFoundError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)



if __name__ == "__main__":
    main()