# Отчет по лабораторной работе №9

## CSV-хранилище студентов

В `group.py` реализованы функции для создания и чтения CSV-хранилища,
добавления, вывода, поиска, обновления и удаления студентов. Записи
валидируются по модели `Student` из ЛР8; повторное ФИО добавить нельзя.

В `cli_students.py` доступны команды `add`, `list`, `find`, `update`,
`remove` и `stats`.

## Проверка работы

Команды запускались из корня репозитория. Хранилище:
`data/lab09/students.csv`.

### Добавление студентов

```powershell
python -m src.lab09.cli_students add --fio "Иванов Иван Иванович" --birthdate "2007-10-10" --group "БИВТ-26-6-1" --gpa 4.3
python -m src.lab09.cli_students add --fio "Петрова Анна Сергеевна" --birthdate "2006-12-01" --group "БИВТ-26-6-1" --gpa 4.9
python -m src.lab09.cli_students add --fio "Сидоров Дмитрий Олегович" --birthdate "2008-03-22" --group "БИВТ-26-6-2" --gpa 3.8
python -m src.lab09.cli_students add --fio "Козлова Мария Андреевна" --birthdate "2007-05-14" --group "БИВТ-26-6-2" --gpa 4.5
```

![Добавление студентов](../../images/lab09/adding_students.png)

### Список и сортировка

Проверен вывод списка без сортировки и сортировка по GPA и ФИО.

![Список студентов и сортировка](../../images/lab09/list_students.png)

### Поиск, обновление, удаление и статистика

```powershell
python -m src.lab09.cli_students find --q "иван"
python -m src.lab09.cli_students update --fio "Иванов Иван Иванович" --gpa 4.7
python -m src.lab09.cli_students remove --fio "Сидоров Дмитрий Олегович"
python -m src.lab09.cli_students stats
python -m src.lab09.cli_students list
```

![Поиск, обновление, удаление и статистика](../../images/lab09/finding_removing_updating_stating.png)

### Проверка ошибок

Проверены отклонение GPA вне диапазона от 0 до 5 и запрет повторного
добавления студента с уже существующим ФИО.

![Ошибки валидации и дубликат](../../images/lab09/errors.png)

## Итоговый `students.csv`

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-10-10,БИВТ-26-6-1,4.7
Петрова Анна Сергеевна,2006-12-01,БИВТ-26-6-1,4.9
Козлова Мария Андреевна,2007-05-14,БИВТ-26-6-2,4.5
```
