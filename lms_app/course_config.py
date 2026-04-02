"""
Конфигурация курса DS Math Pro.
Описывает все модули, уроки и файлы курса.
"""

COURSE_TITLE = "DS Math Pro"
COURSE_DESCRIPTION = "Полный курс по Data Science с математическим уклоном — от Python до нейронных сетей"

# Base path will be set dynamically in app.py
# Each module has: id, title, icon (emoji), description, color, estimated_weeks, prerequisites, lessons
# Each lesson has: id, title, type (лекция/практика/дз/проект), file_path (relative to course root), description

MODULES = [
    {
        "id": "module-0",
        "number": "0",
        "title": "Подготовка среды",
        "icon": "🚀",
        "color": "#10B981",
        "description": "Настройка Google Colab для работы",
        "estimated_weeks": 0.5,
        "prerequisites": [],
        "phase": "Старт",
        "lessons": [
            {"id": "m0-01", "title": "Настройка Google Colab", "type": "старт", "file": "0 Подготовка среды/01_СТАРТ_настройка_Google_Colab.ipynb", "duration_min": 30, "description": "Первый запуск, типы ячеек, Shift+Enter"}
        ],
        "materials": []
    },
    {
        "id": "module-2",
        "number": "2",
        "title": "Python Base",
        "icon": "🐍",
        "color": "#3B82F6",
        "description": "Основы программирования на Python с нуля",
        "estimated_weeks": 6,
        "prerequisites": ["module-0"],
        "phase": "Основы",
        "lessons": [
            {"id": "m2-01", "title": "Числа: int, float", "type": "лекция", "file": "2 Python Base/Урок_1_Числа/01_ЛЕКЦИЯ_числа_int_float.ipynb", "duration_min": 45, "description": "Целые и дробные числа, арифметика"},
            {"id": "m2-02", "title": "Числа: практика", "type": "практика", "file": "2 Python Base/Урок_1_Числа/02_ПРАКТИКА_числа_int_float.ipynb", "duration_min": 40, "description": "Упражнения с числами"},
            {"id": "m2-03", "title": "ДЗ: Числа", "type": "дз", "file": "2 Python Base/Домашние_задания/01_ДЗ_числа_int_float.ipynb", "duration_min": 30, "description": "Домашнее задание по числам"},
            {"id": "m2-04", "title": "Условия: if/else", "type": "лекция", "file": "2 Python Base/Урок_2_Условия/01_ЛЕКЦИЯ_условия_if_else.ipynb", "duration_min": 45, "description": "Условные конструкции, булевы значения"},
            {"id": "m2-05", "title": "Условия: практика", "type": "практика", "file": "2 Python Base/Урок_2_Условия/02_ПРАКТИКА_условия_if_else.ipynb", "duration_min": 40, "description": "Упражнения с условиями"},
            {"id": "m2-06", "title": "ДЗ: Условия", "type": "дз", "file": "2 Python Base/Домашние_задания/02_ДЗ_условия_if_else.ipynb", "duration_min": 30, "description": "Домашнее задание по условиям"},
            {"id": "m2-07", "title": "Строки: str", "type": "лекция", "file": "2 Python Base/Урок_3_Строки/01_ЛЕКЦИЯ_строки_str.ipynb", "duration_min": 50, "description": "Работа со строками, методы строк"},
            {"id": "m2-08", "title": "Строки: практика", "type": "практика", "file": "2 Python Base/Урок_3_Строки/02_ПРАКТИКА_строки_str.ipynb", "duration_min": 40, "description": "Упражнения со строками"},
            {"id": "m2-09", "title": "ДЗ: Строки", "type": "дз", "file": "2 Python Base/Домашние_задания/03_ДЗ_строки_str.ipynb", "duration_min": 30, "description": "Домашнее задание по строкам"},
            {"id": "m2-10", "title": "Списки: list", "type": "лекция", "file": "2 Python Base/Урок_4_Списки/01_ЛЕКЦИЯ_списки_list.ipynb", "duration_min": 50, "description": "Создание и изменение списков"},
            {"id": "m2-11", "title": "Списки: практика", "type": "практика", "file": "2 Python Base/Урок_4_Списки/02_ПРАКТИКА_списки_list.ipynb", "duration_min": 40, "description": "Упражнения со списками"},
            {"id": "m2-12", "title": "ДЗ: Списки", "type": "дз", "file": "2 Python Base/Домашние_задания/04_ДЗ_списки_list.ipynb", "duration_min": 30, "description": "Домашнее задание по спискам"},
            {"id": "m2-13", "title": "Циклы: for", "type": "лекция", "file": "2 Python Base/Урок_5_Циклы/01_ЛЕКЦИЯ_циклы_for.ipynb", "duration_min": 50, "description": "Цикл for, итерация по коллекциям"},
            {"id": "m2-14", "title": "Циклы: практика", "type": "практика", "file": "2 Python Base/Урок_5_Циклы/02_ПРАКТИКА_циклы_for.ipynb", "duration_min": 40, "description": "Упражнения с циклами"},
            {"id": "m2-15", "title": "ДЗ: Циклы", "type": "дз", "file": "2 Python Base/Домашние_задания/05_ДЗ_циклы_for.ipynb", "duration_min": 30, "description": "Домашнее задание по циклам"},
            {"id": "m2-16", "title": "Списки ч.2: comprehension", "type": "лекция", "file": "2 Python Base/Урок_6_Списки_ч2/01_ЛЕКЦИЯ_списки_часть2.ipynb", "duration_min": 45, "description": "List comprehension, генераторы списков"},
            {"id": "m2-17", "title": "List comprehension: практика", "type": "практика", "file": "2 Python Base/Урок_6_Списки_ч2/02_ПРАКТИКА_list_comprehension.ipynb", "duration_min": 40, "description": "Упражнения с list comprehension"},
            {"id": "m2-18", "title": "Словари: dict", "type": "лекция", "file": "2 Python Base/Урок_7_Словари/01_ЛЕКЦИЯ_словари_dict.ipynb", "duration_min": 50, "description": "Словари, ключи и значения"},
            {"id": "m2-19", "title": "Словари: практика", "type": "практика", "file": "2 Python Base/Урок_7_Словари/02_ПРАКТИКА_словари_dict.ipynb", "duration_min": 40, "description": "Упражнения со словарями"},
            {"id": "m2-20", "title": "ДЗ: Словари", "type": "дз", "file": "2 Python Base/Домашние_задания/07_ДЗ_словари_dict.ipynb", "duration_min": 30, "description": "Домашнее задание по словарям"},
            {"id": "m2-21", "title": "Функции: def", "type": "лекция", "file": "2 Python Base/Урок_8_Функции/01_ЛЕКЦИЯ_функции_def.ipynb", "duration_min": 55, "description": "Создание функций, параметры, return"},
            {"id": "m2-22", "title": "Функции: практика ч.1", "type": "практика", "file": "2 Python Base/Урок_8_Функции/02_ПРАКТИКА_функции_часть1.ipynb", "duration_min": 40, "description": "Упражнения с функциями"},
            {"id": "m2-23", "title": "Функции: практика ч.2", "type": "практика", "file": "2 Python Base/Урок_8_Функции/03_ПРАКТИКА_функции_часть2.ipynb", "duration_min": 40, "description": "Продвинутые упражнения с функциями"},
            {"id": "m2-24", "title": "ДЗ: Функции", "type": "дз", "file": "2 Python Base/Домашние_задания/08_ДЗ_функции_def.ipynb", "duration_min": 30, "description": "Домашнее задание по функциям"},
        ],
        "materials": [
            {"title": "Python Basics", "type": "pdf", "file": "2 Python Base/Python Basics.pdf"},
            {"title": "What is Python", "type": "pdf", "file": "2 Python Base/What is Python.pdf"},
            {"title": "Python DS Data", "type": "pdf", "file": "2 Python Base/Python DS Data.pdf"},
            {"title": "Грокаем алгоритмы", "type": "pdf", "file": "2 Python Base/Грокаем алгоритмы.pdf"},
        ]
    },
    {
        "id": "module-9",
        "number": "9",
        "title": "ООП",
        "icon": "🏗️",
        "color": "#8B5CF6",
        "description": "Объектно-ориентированное программирование",
        "estimated_weeks": 2,
        "prerequisites": ["module-2"],
        "phase": "Основы",
        "lessons": [
            {"id": "m9-01", "title": "Введение в ООП", "type": "лекция", "file": "9 OOP/01_ЛЕКЦИЯ_введение_в_ООП.ipynb", "duration_min": 60, "description": "Классы, объекты, методы"},
            {"id": "m9-02", "title": "Задача трёх тел", "type": "практика", "file": "9 OOP/02_ПРАКТИКА_задача_трёх_тел.ipynb", "duration_min": 45, "description": "Моделирование физической задачи"},
            {"id": "m9-03", "title": "Задачи на ООП", "type": "практика", "file": "9 OOP/03_ПРАКТИКА_задачи_ООП.ipynb", "duration_min": 50, "description": "Практические задачи"},
            {"id": "m9-04", "title": "Декораторы", "type": "лекция", "file": "9 OOP/04_ЛЕКЦИЯ_декораторы.ipynb", "duration_min": 55, "description": "Паттерн декоратор в Python"},
            {"id": "m9-05", "title": "ООП продвинутый", "type": "лекция", "file": "9 OOP/05_ЛЕКЦИЯ_ООП_продвинутый.ipynb", "duration_min": 60, "description": "Продвинутые концепции ООП"},
            {"id": "m9-06", "title": "Наследование", "type": "практика", "file": "9 OOP/06_ПРАКТИКА_наследование.ipynb", "duration_min": 50, "description": "Наследование классов"},
        ],
        "materials": []
    },
    {
        "id": "module-25",
        "number": "2.5",
        "title": "Математика через Python",
        "icon": "📐",
        "color": "#F59E0B",
        "description": "Математические основы для Data Science через код и жизненные примеры",
        "estimated_weeks": 2,
        "prerequisites": ["module-2"],
        "phase": "Математика",
        "lessons": [
            {"id": "m25-01", "title": "Дроби, проценты, пропорции", "type": "лекция", "file": "2.5 Математика через Python/01_ЛЕКЦИЯ_дроби_проценты_пропорции.ipynb", "duration_min": 50, "description": "Скидки, наценки, чаевые через Python"},
            {"id": "m25-02", "title": "Функции и графики", "type": "лекция", "file": "2.5 Математика через Python/02_ЛЕКЦИЯ_функции_и_графики.ipynb", "duration_min": 55, "description": "y=f(x), matplotlib, линейные и квадратичные функции"},
            {"id": "m25-03", "title": "Координатная плоскость", "type": "лекция", "file": "2.5 Математика через Python/03_ЛЕКЦИЯ_координатная_плоскость.ipynb", "duration_min": 45, "description": "Координаты, расстояния, scatter plot"},
            {"id": "m25-04", "title": "Что такое вектор", "type": "лекция", "file": "2.5 Математика через Python/04_ЛЕКЦИЯ_что_такое_вектор.ipynb", "duration_min": 55, "description": "Векторы через NumPy, длина, скалярное произведение"},
            {"id": "m25-05", "title": "Что такое матрица", "type": "лекция", "file": "2.5 Математика через Python/05_ЛЕКЦИЯ_что_такое_матрица.ipynb", "duration_min": 55, "description": "Матрицы, транспонирование, умножение"},
            {"id": "m25-06", "title": "Среднее, медиана, дисперсия", "type": "лекция", "file": "2.5 Математика через Python/06_ЛЕКЦИЯ_среднее_медиана_дисперсия.ipynb", "duration_min": 50, "description": "Базовая статистика через примеры"},
        ],
        "materials": []
    },
    {
        "id": "module-3",
        "number": "3",
        "title": "NumPy",
        "icon": "🔢",
        "color": "#06B6D4",
        "description": "Работа с массивами, линейная алгебра, визуализация",
        "estimated_weeks": 3,
        "prerequisites": ["module-25"],
        "phase": "Инструменты",
        "lessons": [
            {"id": "m3-01", "title": "NumPy основы: лекция", "type": "лекция", "file": "3 Numpy/Numpy Theory/01_ЛЕКЦИЯ_numpy_основы.ipynb", "duration_min": 55, "description": "Создание массивов, индексация, срезы"},
            {"id": "m3-02", "title": "NumPy основы: практика", "type": "практика", "file": "3 Numpy/Numpy Theory/02_ПРАКТИКА_numpy_основы.ipynb", "duration_min": 45, "description": "Упражнения с массивами"},
            {"id": "m3-03", "title": "ДЗ: NumPy основы", "type": "дз", "file": "3 Numpy/HW/01_ДЗ_numpy_основы.ipynb", "duration_min": 40, "description": "Домашнее задание"},
            {"id": "m3-04", "title": "NumPy продвинутый: лекция", "type": "лекция", "file": "3 Numpy/Numpy Theory/03_ЛЕКЦИЯ_numpy_продвинутый.ipynb", "duration_min": 55, "description": "Broadcasting, vectorization"},
            {"id": "m3-05", "title": "NumPy продвинутый: практика", "type": "практика", "file": "3 Numpy/Numpy Theory/04_ПРАКТИКА_numpy_продвинутый.ipynb", "duration_min": 45, "description": "Продвинутые упражнения"},
            {"id": "m3-06", "title": "ДЗ: NumPy продвинутый", "type": "дз", "file": "3 Numpy/HW/02_ДЗ_numpy_продвинутый.ipynb", "duration_min": 40, "description": "Домашнее задание"},
            {"id": "m3-07", "title": "Визуализация: лекция", "type": "лекция", "file": "3 Numpy/Synthetics & Visualization/01_ЛЕКЦИЯ_визуализация.ipynb", "duration_min": 50, "description": "Matplotlib: графики, диаграммы"},
            {"id": "m3-08", "title": "Визуализация: практика", "type": "практика", "file": "3 Numpy/Synthetics & Visualization/02_ПРАКТИКА_визуализация.ipynb", "duration_min": 45, "description": "Упражнения по визуализации"},
            {"id": "m3-09", "title": "Линейная алгебра: векторы", "type": "практика", "file": "3 Numpy/Linear Algebra (Matrix)/01_ПРАКТИКА_векторы.ipynb", "duration_min": 50, "description": "Операции с векторами"},
            {"id": "m3-10", "title": "Линейная алгебра: матрицы", "type": "практика", "file": "3 Numpy/Linear Algebra (Matrix)/02_ПРАКТИКА_матрицы.ipynb", "duration_min": 50, "description": "Операции с матрицами"},
            {"id": "m3-11", "title": "Координаты и расстояние", "type": "практика", "file": "3 Numpy/Linear Algebra (Matrix)/03_ПРАКТИКА_координаты_расстояние.ipynb", "duration_min": 40, "description": "Метрики расстояния"},
            {"id": "m3-12", "title": "K-Means (бонус)", "type": "практика", "file": "3 Numpy/Numpy Theory/05_ПРАКТИКА_kmeans.ipynb", "duration_min": 45, "description": "Первый алгоритм ML на NumPy"},
        ],
        "materials": [
            {"title": "Презентация: NumPy", "type": "pptx", "file": "3 Numpy/Numpy Theory/Презентация_NumPy.pptx"},
            {"title": "Презентация: Линейная Алгебра", "type": "pptx", "file": "3 Numpy/Linear Algebra (Matrix)/Презентация_Линейная_Алгебра.pptx"},
        ]
    },
    {
        "id": "module-4",
        "number": "4",
        "title": "Pandas",
        "icon": "🐼",
        "color": "#EC4899",
        "description": "Работа с табличными данными — главный инструмент Data Scientist",
        "estimated_weeks": 3,
        "prerequisites": ["module-3"],
        "phase": "Инструменты",
        "lessons": [
            {"id": "m4-01", "title": "Series: лекция", "type": "лекция", "file": "4 Pandas/01_ЛЕКЦИЯ_series.ipynb", "duration_min": 45, "description": "Pandas Series — одномерные данные"},
            {"id": "m4-02", "title": "Series: практика", "type": "практика", "file": "4 Pandas/02_ПРАКТИКА_series.ipynb", "duration_min": 40, "description": "Упражнения с Series"},
            {"id": "m4-03", "title": "DataFrame: лекция", "type": "лекция", "file": "4 Pandas/03_ЛЕКЦИЯ_dataframe.ipynb", "duration_min": 55, "description": "DataFrame — таблицы данных"},
            {"id": "m4-04", "title": "DataFrame: практика", "type": "практика", "file": "4 Pandas/04_ПРАКТИКА_dataframe.ipynb", "duration_min": 45, "description": "Упражнения с DataFrame"},
            {"id": "m4-05", "title": "ДЗ: DataFrame", "type": "дз", "file": "4 Pandas/HW/01_ДЗ_dataframe.ipynb", "duration_min": 40, "description": "Домашнее задание"},
            {"id": "m4-06", "title": "Очистка данных", "type": "лекция", "file": "4 Pandas/05_ЛЕКЦИЯ_очистка_данных.ipynb", "duration_min": 50, "description": "fillna, duplicated, пропуски"},
            {"id": "m4-07", "title": "ДЗ: Очистка данных", "type": "дз", "file": "4 Pandas/HW/02_ДЗ_очистка_данных.ipynb", "duration_min": 40, "description": "Домашнее задание"},
            {"id": "m4-08", "title": "Группировка: groupby", "type": "лекция", "file": "4 Pandas/06_ЛЕКЦИЯ_группировка_groupby.ipynb", "duration_min": 50, "description": "Агрегация и группировка данных"},
            {"id": "m4-09", "title": "Merge/Join: лекция", "type": "лекция", "file": "4 Pandas/Merge/01_ЛЕКЦИЯ_merge_join.ipynb", "duration_min": 50, "description": "Объединение таблиц"},
            {"id": "m4-10", "title": "Проект: фильмы", "type": "проект", "file": "4 Pandas/Merge/02_ПРОЕКТ_фильмы_merge.ipynb", "duration_min": 60, "description": "Анализ данных о фильмах"},
            {"id": "m4-11", "title": "Проект: сейсмические данные", "type": "проект", "file": "4 Pandas/07_ПРОЕКТ_сейсмические_данные.ipynb", "duration_min": 60, "description": "Анализ сейсмических данных"},
        ],
        "materials": [
            {"title": "Презентация: Pandas", "type": "pptx", "file": "4 Pandas/Презентация_Pandas.pptx"},
        ]
    },
    {
        "id": "module-5",
        "number": "5",
        "title": "Статистика",
        "icon": "📊",
        "color": "#EF4444",
        "description": "Математическая статистика, распределения, гипотезы, A/B тесты",
        "estimated_weeks": 4,
        "prerequisites": ["module-4"],
        "phase": "Математика",
        "lessons": [
            {"id": "m5-01", "title": "Визуализация данных: лекция", "type": "лекция", "file": "5 Statistics/01_ЛЕКЦИЯ_визуализация_данных.ipynb", "duration_min": 55, "description": "Типы графиков, когда что использовать"},
            {"id": "m5-02", "title": "Визуализация данных: практика", "type": "практика", "file": "5 Statistics/02_ПРАКТИКА_визуализация_данных.ipynb", "duration_min": 45, "description": "Упражнения по визуализации"},
            {"id": "m5-03", "title": "Описательная статистика", "type": "лекция", "file": "5 Statistics/03_ЛЕКЦИЯ_описательная_статистика.ipynb", "duration_min": 55, "description": "mean, median, std, квартили, boxplot, выбросы"},
            {"id": "m5-04", "title": "Распределения", "type": "лекция", "file": "5 Statistics/04_ЛЕКЦИЯ_распределения.ipynb", "duration_min": 60, "description": "Нормальное, равномерное, биномиальное, ЦПТ"},
            {"id": "m5-05", "title": "Корреляция", "type": "лекция", "file": "5 Statistics/05_ЛЕКЦИЯ_корреляция.ipynb", "duration_min": 50, "description": "Пирсон, тепловые карты, ложная корреляция"},
            {"id": "m5-06", "title": "Гипотезы и A/B тест", "type": "лекция", "file": "5 Statistics/06_ЛЕКЦИЯ_гипотезы_и_AB_тест.ipynb", "duration_min": 65, "description": "H0/H1, p-value, t-test, A/B тестирование"},
        ],
        "materials": [
            {"title": "Презентация: Математическая Статистика", "type": "pptx", "file": "5 Statistics/Презентация_Математическая_Статистика.pptx"},
            {"title": "Анализ данных на компьютере (Тюрин, Макарова)", "type": "pdf", "file": "5 Statistics/Books/АНАЛИЗ ДАННЫХ на компьютере Тюрин и Макарова.pdf"},
            {"title": "Теория вероятностей и мат. статистика (Гмурман)", "type": "pdf", "file": "5 Statistics/Books/Теория вероятностей и мат статистикам Гмурман.pdf"},
            {"title": "Статистическая физика", "type": "pdf", "file": "5 Statistics/Books/Статистическая физика.pdf"},
            {"title": "Статистическая механика (Светлицкий)", "type": "pdf", "file": "5 Statistics/Books/Статистическая механика и теория надежности Светлицкий.pdf"},
        ]
    },
    {
        "id": "module-11",
        "number": "11",
        "title": "SQL Основы",
        "icon": "🗄️",
        "color": "#14B8A6",
        "description": "Запросы к базам данных через Python — SELECT, GROUP BY, JOIN",
        "estimated_weeks": 2,
        "prerequisites": ["module-4"],
        "phase": "Инструменты",
        "lessons": [
            {"id": "m11-01", "title": "SQL: SELECT, WHERE", "type": "лекция", "file": "11 SQL Основы/01_ЛЕКЦИЯ_SQL_введение_SELECT.ipynb", "duration_min": 60, "description": "Основы SQL: выборка и фильтрация"},
            {"id": "m11-02", "title": "SQL: GROUP BY, агрегация", "type": "лекция", "file": "11 SQL Основы/02_ЛЕКЦИЯ_SQL_агрегация_GROUP_BY.ipynb", "duration_min": 55, "description": "COUNT, SUM, AVG, GROUP BY, HAVING"},
            {"id": "m11-03", "title": "SQL: JOIN", "type": "лекция", "file": "11 SQL Основы/03_ЛЕКЦИЯ_SQL_JOIN_объединение_таблиц.ipynb", "duration_min": 60, "description": "INNER JOIN, LEFT JOIN, множественные JOIN"},
        ],
        "materials": []
    },
    {
        "id": "module-7",
        "number": "7",
        "title": "DS Classic (ML)",
        "icon": "🤖",
        "color": "#7C3AED",
        "description": "Классическое машинное обучение — от регрессии до ансамблей",
        "estimated_weeks": 8,
        "prerequisites": ["module-5"],
        "phase": "Machine Learning",
        "lessons": [
            {"id": "m7-01", "title": "Введение в ML", "type": "лекция", "file": "7 DS Classic/00_ЛЕКЦИЯ_введение_в_ML.ipynb", "duration_min": 60, "description": "Что такое ML, типы задач"},
            {"id": "m7-02", "title": "Линейная регрессия ч.1", "type": "практика", "file": "7 DS Classic/Linerar Regression/01_ПРАКТИКА_линейная_регрессия_ч1.ipynb", "duration_min": 55, "description": "OLS, метод наименьших квадратов"},
            {"id": "m7-03", "title": "Линейная регрессия ч.2", "type": "практика", "file": "7 DS Classic/Linerar Regression/02_ПРАКТИКА_линейная_регрессия_ч2.ipynb", "duration_min": 50, "description": "Регуляризация, Ridge, Lasso"},
            {"id": "m7-04", "title": "Градиентный спуск", "type": "практика", "file": "7 DS Classic/Linerar Regression/03_ПРАКТИКА_градиентный_спуск.ipynb", "duration_min": 55, "description": "Оптимизация функции потерь"},
            {"id": "m7-05", "title": "SGD регрессия", "type": "практика", "file": "7 DS Classic/Linerar Regression/04_ПРАКТИКА_SGD_регрессия.ipynb", "duration_min": 50, "description": "Стохастический градиентный спуск"},
            {"id": "m7-06", "title": "ДЗ: Линейная регрессия", "type": "дз", "file": "7 DS Classic/HW/01_ДЗ_линейная_регрессия.ipynb", "duration_min": 60, "description": "Домашнее задание"},
            {"id": "m7-07", "title": "Классификация: введение", "type": "лекция", "file": "7 DS Classic/Linear Classification/01_ЛЕКЦИЯ_классификация_введение.ipynb", "duration_min": 55, "description": "Задача классификации"},
            {"id": "m7-08", "title": "Классификация: практика", "type": "практика", "file": "7 DS Classic/Linear Classification/02_ПРАКТИКА_классификация.ipynb", "duration_min": 50, "description": "Упражнения по классификации"},
            {"id": "m7-09", "title": "Логистическая регрессия: лекция", "type": "лекция", "file": "7 DS Classic/Linear Classification/03_ЛЕКЦИЯ_логистическая_регрессия.ipynb", "duration_min": 55, "description": "Sigmoid, cross-entropy"},
            {"id": "m7-10", "title": "Логистическая регрессия: практика", "type": "практика", "file": "7 DS Classic/Linear Classification/04_ПРАКТИКА_логистическая_регрессия.ipynb", "duration_min": 50, "description": "Упражнения"},
            {"id": "m7-11", "title": "Проект: кредитный скоринг", "type": "проект", "file": "7 DS Classic/Linear Classification/05_ПРОЕКТ_кредитный_скоринг.ipynb", "duration_min": 75, "description": "Реальный проект по кредитному скорингу"},
            {"id": "m7-12", "title": "Деревья решений: вручную", "type": "практика", "file": "7 DS Classic/Decision Trees/01_ПРАКТИКА_деревья_вручную.ipynb", "duration_min": 50, "description": "Построение дерева вручную"},
            {"id": "m7-13", "title": "Деревья решений: демо", "type": "практика", "file": "7 DS Classic/Decision Trees/02_ПРАКТИКА_деревья_демо.ipynb", "duration_min": 45, "description": "Визуализация деревьев"},
            {"id": "m7-14", "title": "Optuna: подбор параметров", "type": "практика", "file": "7 DS Classic/Decision Trees/03_ПРАКТИКА_optuna_подбор_параметров.ipynb", "duration_min": 50, "description": "Автоматический подбор гиперпараметров"},
            {"id": "m7-15", "title": "Bias-Variance, Bagging, RF", "type": "лекция", "file": "7 DS Classic/Decision Trees/Ensembles/01_ЛЕКЦИЯ_bias_variance_bagging_RF.ipynb", "duration_min": 60, "description": "Компромисс смещение-разброс, Random Forest"},
            {"id": "m7-16", "title": "Градиентный бустинг", "type": "лекция", "file": "7 DS Classic/Decision Trees/Ensembles/02_ЛЕКЦИЯ_градиентный_бустинг.ipynb", "duration_min": 60, "description": "XGBoost, CatBoost, LightGBM"},
            {"id": "m7-17", "title": "Стэкинг", "type": "лекция", "file": "7 DS Classic/Decision Trees/Ensembles/03_ЛЕКЦИЯ_стэкинг.ipynb", "duration_min": 50, "description": "Stacking моделей"},
            {"id": "m7-18", "title": "Проект: Kaggle Amazon", "type": "проект", "file": "7 DS Classic/Decision Trees/Ensembles/04_ПРОЕКТ_kaggle_amazon.ipynb", "duration_min": 90, "description": "Kaggle-туториал"},
            {"id": "m7-19", "title": "Кластеризация: введение", "type": "лекция", "file": "7 DS Classic/Unsupervised/Clustering/01_ЛЕКЦИЯ_кластеризация_введение.ipynb", "duration_min": 50, "description": "Обучение без учителя"},
            {"id": "m7-20", "title": "K-Means: практика", "type": "практика", "file": "7 DS Classic/Unsupervised/Clustering/02_ПРАКТИКА_kmeans.ipynb", "duration_min": 45, "description": "Алгоритм K-Means"},
            {"id": "m7-21", "title": "EM-алгоритм, GMM", "type": "практика", "file": "7 DS Classic/Unsupervised/Clustering/03_ПРАКТИКА_EM_GMM.ipynb", "duration_min": 55, "description": "Gaussian Mixture Models"},
            {"id": "m7-22", "title": "t-SNE", "type": "практика", "file": "7 DS Classic/Unsupervised/Clustering/04_ПРАКТИКА_tsne.ipynb", "duration_min": 40, "description": "Визуализация высокоразмерных данных"},
            {"id": "m7-23", "title": "Проект: house.kg", "type": "проект", "file": "7 DS Classic/Projects/01_ПРОЕКТ_house_kg.ipynb", "duration_min": 90, "description": "Предсказание цен на жильё"},
        ],
        "materials": [
            {"title": "Математические методы обучения по прецедентам (Воронцов)", "type": "pdf", "file": "7 DS Classic/Математические методы обучения по прецедентам Воронцов.pdf"},
            {"title": "Decision Trees", "type": "pdf", "file": "7 DS Classic/Decision Trees/Decision Trees.pdf"},
            {"title": "Decision Ensembles", "type": "pdf", "file": "7 DS Classic/Decision Trees/Ensembles/Decision Ensembles.pdf"},
            {"title": "Bias & Variance Tradeoff", "type": "pdf", "file": "7 DS Classic/Decision Trees/Ensembles/Bias & Variance Tradeof.pdf"},
            {"title": "CatBoost, LightGBM", "type": "pdf", "file": "7 DS Classic/Decision Trees/Ensembles/CatBoost (Category Boosting), LightGBM.pdf"},
            {"title": "Unsupervised Learning", "type": "pdf", "file": "7 DS Classic/Unsupervised/Clustering/Unsupervised Learning.pdf"},
            {"title": "Лекции 1-11 (сборник)", "type": "pdf", "file": "7 DS Classic/Linerar Regression/Leterature/Лекция 1.pdf"},
        ]
    },
    {
        "id": "module-10",
        "number": "10",
        "title": "Deep Learning",
        "icon": "🧠",
        "color": "#F97316",
        "description": "Нейронные сети — от нейрона до NLP и компьютерного зрения",
        "estimated_weeks": 6,
        "prerequisites": ["module-7"],
        "phase": "Deep Learning",
        "lessons": [
            {"id": "m10-01", "title": "Модель нейрона", "type": "практика", "file": "10 Deep learning/Week 1/01_ПРАКТИКА_модель_нейрона.ipynb", "duration_min": 50, "description": "Перцептрон, функция активации"},
            {"id": "m10-02", "title": "Простая нейросеть", "type": "практика", "file": "10 Deep learning/Week 1/02_ПРАКТИКА_простая_нейросеть.ipynb", "duration_min": 55, "description": "Нейросеть с нуля на NumPy"},
            {"id": "m10-03", "title": "PyTorch: введение", "type": "практика", "file": "10 Deep learning/Week 2/01_ПРАКТИКА_pytorch_введение.ipynb", "duration_min": 50, "description": "Тензоры, autograd"},
            {"id": "m10-04", "title": "PyTorch: основы", "type": "практика", "file": "10 Deep learning/Week 2/02_ПРАКТИКА_pytorch_основы.ipynb", "duration_min": 50, "description": "nn.Module, DataLoader"},
            {"id": "m10-05", "title": "PyTorch: FCNN", "type": "практика", "file": "10 Deep learning/Week 2/03_ПРАКТИКА_pytorch_fcnn.ipynb", "duration_min": 55, "description": "Полносвязная нейронная сеть"},
            {"id": "m10-06", "title": "PyTorch: лаб 1", "type": "практика", "file": "10 Deep learning/Week 2/04_ПРАКТИКА_pytorch_лаб1.ipynb", "duration_min": 60, "description": "Лабораторная работа"},
            {"id": "m10-07", "title": "Активации и веса", "type": "практика", "file": "10 Deep learning/Week 3/01_ПРАКТИКА_активации_и_веса.ipynb", "duration_min": 50, "description": "ReLU, sigmoid, инициализация весов"},
            {"id": "m10-08", "title": "BatchNorm, Dropout", "type": "практика", "file": "10 Deep learning/Week 3/02_ПРАКТИКА_batchnorm_dropout.ipynb", "duration_min": 50, "description": "Регуляризация нейросетей"},
            {"id": "m10-09", "title": "LeNet-5 на MNIST", "type": "практика", "file": "10 Deep learning/Week 4/01_ПРАКТИКА_lenet5_mnist.ipynb", "duration_min": 55, "description": "Свёрточная нейросеть"},
            {"id": "m10-10", "title": "LeNet: реализация PyTorch", "type": "практика", "file": "10 Deep learning/Week 4/02_ПРАКТИКА_lenet_pytorch.ipynb", "duration_min": 50, "description": "CNN на PyTorch"},
            {"id": "m10-11", "title": "Transfer Learning", "type": "практика", "file": "10 Deep learning/Week 4/03_ПРАКТИКА_transfer_learning.ipynb", "duration_min": 55, "description": "Использование предобученных моделей"},
            {"id": "m10-12", "title": "NLP: токенизация", "type": "практика", "file": "10 Deep learning/Week 5/01_ПРАКТИКА_токенизация.ipynb", "duration_min": 45, "description": "Разбиение текста на токены"},
            {"id": "m10-13", "title": "NLP: предобработка текста", "type": "практика", "file": "10 Deep learning/Week 5/02_ПРАКТИКА_предобработка_текста.ipynb", "duration_min": 45, "description": "Стемминг, лемматизация, стоп-слова"},
            {"id": "m10-14", "title": "Word Embeddings", "type": "практика", "file": "10 Deep learning/Week 5/03_ПРАКТИКА_word_embeddings.ipynb", "duration_min": 55, "description": "Word2Vec, GloVe"},
            {"id": "m10-15", "title": "RNN / LSTM", "type": "практика", "file": "10 Deep learning/Week 6/01_ПРАКТИКА_RNN_LSTM.ipynb", "duration_min": 60, "description": "Рекуррентные нейросети"},
        ],
        "materials": [
            {"title": "Intro to Deep Learning", "type": "pdf", "file": "10 Deep learning/Week 1/Intro to Deep Learning.pdf"},
            {"title": "Model of Neuron", "type": "pdf", "file": "10 Deep learning/Week 1/Model of neuron.pdf"},
            {"title": "Полносвязная нейронная сеть", "type": "pdf", "file": "10 Deep learning/Week 2/Полносвязная нейронная сеть.pdf"},
            {"title": "Activation Functions", "type": "pdf", "file": "10 Deep learning/Week 3/Activation functions.pdf"},
            {"title": "Optimization & Regularization", "type": "pdf", "file": "10 Deep learning/Week 3/Optimization and regularization.pdf"},
            {"title": "Weights Initialization", "type": "pdf", "file": "10 Deep learning/Week 3/Weights initialization.pdf"},
            {"title": "Convolutional Neural Networks", "type": "pdf", "file": "10 Deep learning/Week 4/Convolutional Neural Networks.pdf"},
            {"title": "Transfer Learning", "type": "pdf", "file": "10 Deep learning/Week 4/Transfer Learning.pdf"},
            {"title": "Intro to NLP", "type": "pdf", "file": "10 Deep learning/Week 5/Intro to NLP.pdf"},
            {"title": "Word Embeddings", "type": "pdf", "file": "10 Deep learning/Week 5/Word embeddings.pdf"},
            {"title": "Recurrent Neural Network", "type": "pdf", "file": "10 Deep learning/Week 6/Recurrent Neural Network.pdf"},
            {"title": "LSTM & GRU", "type": "pdf", "file": "10 Deep learning/Week 6/Long short term memory Gated Recurrent Unit.pdf"},
        ]
    },
    {
        "id": "module-6",
        "number": "6",
        "title": "Проекты",
        "icon": "💼",
        "color": "#D946EF",
        "description": "Практические проекты на реальных данных для портфолио",
        "estimated_weeks": 3,
        "prerequisites": ["module-7"],
        "phase": "Практика",
        "lessons": [
            {"id": "m6-01", "title": "Проект: DataSanta", "type": "проект", "file": "6 Projects/01_ПРОЕКТ_datasanta.ipynb", "duration_min": 120, "description": "Соревнование по анализу данных"},
            {"id": "m6-02", "title": "Проект: Фильмы SQL + Merge", "type": "проект", "file": "6 Projects/02_ПРОЕКТ_фильмы_sql_merge.ipynb", "duration_min": 90, "description": "Анализ данных о фильмах"},
        ],
        "materials": []
    },
    {
        "id": "module-12",
        "number": "12",
        "title": "n8n: Автоматизация",
        "icon": "🔄",
        "color": "#FF6D5A",
        "description": "Автоматизация рабочих процессов с n8n — от простых workflow до сложных ETL-пайплайнов и интеграций",
        "estimated_weeks": 3,
        "prerequisites": ["module-2"],
        "phase": "Инструменты",
        "lessons": [
            {"id": "m12-01", "title": "Введение в n8n", "type": "лекция", "file": "12 n8n Автоматизация/01_ЛЕКЦИЯ_введение_n8n.ipynb", "duration_min": 45, "description": "Что такое n8n, архитектура, сравнение с Zapier/Make, установка"},
            {"id": "m12-02", "title": "Первый workflow", "type": "практика", "file": "12 n8n Автоматизация/02_ПРАКТИКА_первый_workflow.ipynb", "duration_min": 60, "description": "Создание первого workflow: триггеры, HTTP Request, JSON-данные"},
            {"id": "m12-03", "title": "Ноды и триггеры", "type": "лекция", "file": "12 n8n Автоматизация/03_ЛЕКЦИЯ_ноды_и_триггеры.ipynb", "duration_min": 45, "description": "Типы нод, Action/Trigger/Logic, Webhook, Cron, IF/Switch/Merge"},
            {"id": "m12-04", "title": "Работа с API", "type": "практика", "file": "12 n8n Автоматизация/04_ПРАКТИКА_работа_с_API.ipynb", "duration_min": 60, "description": "REST API, авторизация, парсинг JSON, обработка ошибок, пагинация"},
            {"id": "m12-05", "title": "Данные и трансформации", "type": "лекция", "file": "12 n8n Автоматизация/05_ЛЕКЦИЯ_данные_и_трансформации.ipynb", "duration_min": 45, "description": "Модель данных n8n, expressions, Code Node, фильтрация, маппинг"},
            {"id": "m12-06", "title": "ETL-пайплайн", "type": "практика", "file": "12 n8n Автоматизация/06_ПРАКТИКА_ETL_пайплайн.ipynb", "duration_min": 75, "description": "Построение ETL: извлечение из API, трансформация, загрузка в БД"},
            {"id": "m12-07", "title": "Интеграции и сервисы", "type": "лекция", "file": "12 n8n Автоматизация/07_ЛЕКЦИЯ_интеграции_и_сервисы.ipynb", "duration_min": 45, "description": "Telegram, Slack, Google Sheets, PostgreSQL, Notion, GitHub"},
            {"id": "m12-08", "title": "Telegram-бот", "type": "практика", "file": "12 n8n Автоматизация/08_ПРАКТИКА_telegram_bot.ipynb", "duration_min": 60, "description": "Создание Telegram-бота с webhook, кнопками и внешним API"},
            {"id": "m12-09", "title": "Продвинутые паттерны", "type": "лекция", "file": "12 n8n Автоматизация/09_ЛЕКЦИЯ_продвинутые_паттерны.ipynb", "duration_min": 45, "description": "Error handling, sub-workflows, rate limiting, мониторинг, best practices"},
            {"id": "m12-10", "title": "Проект: Система мониторинга данных", "type": "проект", "file": "12 n8n Автоматизация/10_ПРОЕКТ_автоматизация_данных.ipynb", "duration_min": 120, "description": "Сбор данных из 3 источников, агрегация, отчёт в Telegram/Email"},
        ],
        "materials": []
    },
    {
        "id": "module-13",
        "number": "13",
        "title": "Dify: AI-приложения",
        "icon": "🧩",
        "color": "#1E88E5",
        "description": "Создание AI-приложений с Dify — от простых чат-ботов до RAG-систем и сложных AI-воркфлоу",
        "estimated_weeks": 3,
        "prerequisites": ["module-10"],
        "phase": "AI Tools",
        "lessons": [
            {"id": "m13-01", "title": "Введение в Dify", "type": "лекция", "file": "13 Dify AI-приложения/01_ЛЕКЦИЯ_введение_Dify.ipynb", "duration_min": 45, "description": "Что такое Dify, сравнение с LangChain/Flowise, архитектура, установка"},
            {"id": "m13-02", "title": "Первое AI-приложение", "type": "практика", "file": "13 Dify AI-приложения/02_ПРАКТИКА_первое_приложение.ipynb", "duration_min": 60, "description": "Создание чат-бота: выбор модели, system prompt, параметры, публикация"},
            {"id": "m13-03", "title": "RAG: основы", "type": "лекция", "file": "13 Dify AI-приложения/03_ЛЕКЦИЯ_RAG_основы.ipynb", "duration_min": 50, "description": "Retrieval-Augmented Generation: архитектура, embeddings, chunking, vector DB"},
            {"id": "m13-04", "title": "RAG-приложение", "type": "практика", "file": "13 Dify AI-приложения/04_ПРАКТИКА_RAG_приложение.ipynb", "duration_min": 75, "description": "Загрузка документов, Knowledge Base, настройка retrieval, оценка качества"},
            {"id": "m13-05", "title": "Prompt Engineering", "type": "лекция", "file": "13 Dify AI-приложения/05_ЛЕКЦИЯ_prompt_engineering.ipynb", "duration_min": 45, "description": "System prompts, few-shot, переменные, Jinja2, prompt chaining"},
            {"id": "m13-06", "title": "Чатбот с инструментами", "type": "практика", "file": "13 Dify AI-приложения/06_ПРАКТИКА_chatbot_с_инструментами.ipynb", "duration_min": 60, "description": "Tools: Web Search, Custom API tools, Function Calling, agent-режим"},
            {"id": "m13-07", "title": "Workflows", "type": "лекция", "file": "13 Dify AI-приложения/07_ЛЕКЦИЯ_workflows.ipynb", "duration_min": 45, "description": "Визуальный конструктор, типы нод, переменные, итерации, параллелизм"},
            {"id": "m13-08", "title": "Workflow-приложение", "type": "практика", "file": "13 Dify AI-приложения/08_ПРАКТИКА_workflow_приложение.ipynb", "duration_min": 75, "description": "Многошаговая обработка: классификация → извлечение → генерация отчёта"},
            {"id": "m13-09", "title": "Продакшн и API", "type": "лекция", "file": "13 Dify AI-приложения/09_ЛЕКЦИЯ_продакшн_и_API.ipynb", "duration_min": 45, "description": "REST API, аутентификация, мониторинг, логи, мульти-тенант, безопасность"},
            {"id": "m13-10", "title": "Проект: AI-ассистент", "type": "проект", "file": "13 Dify AI-приложения/10_ПРОЕКТ_AI_ассистент.ipynb", "duration_min": 120, "description": "RAG + Tools + Workflow для анализа документов с API-интеграцией"},
        ],
        "materials": []
    },
]

# ============================================================
# Career Tracks (Профессии) — эволюция от Data Engineer до AI Architect
# ============================================================

CAREER_TRACKS = [
    {
        "id": "data-engineer",
        "number": 1,
        "title": "Data Engineer",
        "subtitle": "Собирает и готовит данные",
        "icon": "🔧",
        "color": "#F59E0B",
        "description": "Специалист по сбору, хранению и подготовке данных. Строит пайплайны, работает с базами данных и обеспечивает качество данных для аналитиков и DS.",
        "modules": ["module-0", "module-2", "module-9", "module-11", "module-4", "module-12"],
        "module_focus": {
            "module-4": "Фокус: очистка данных, merge, ETL-операции",
            "module-9": "Фокус: структурный код для пайплайнов",
            "module-11": "Фокус: запросы, джоины, подзапросы",
            "module-12": "Фокус: ETL-пайплайны, автоматизация сбора данных"
        }
    },
    {
        "id": "data-analyst",
        "number": 2,
        "title": "Data Analyst",
        "subtitle": "Анализирует и визуализирует",
        "icon": "📊",
        "color": "#3B82F6",
        "description": "Специалист по анализу данных и визуализации. Находит инсайты, строит дашборды и помогает бизнесу принимать решения на основе данных.",
        "modules": ["module-0", "module-2", "module-25", "module-3", "module-4", "module-5", "module-11", "module-6"],
        "module_focus": {
            "module-3": "Фокус: визуализация данных",
            "module-4": "Фокус: группировка, агрегация, сводные таблицы",
            "module-5": "Фокус: описательная статистика, визуализация",
            "module-6": "Фокус: аналитические проекты"
        }
    },
    {
        "id": "data-scientist",
        "number": 3,
        "title": "Data Scientist",
        "subtitle": "Строит модели и делает прогнозы",
        "icon": "🔬",
        "color": "#8B5CF6",
        "description": "Специалист по построению предиктивных моделей. Применяет статистику и машинное обучение для решения бизнес-задач и создания прогнозов.",
        "modules": ["module-0", "module-2", "module-25", "module-3", "module-4", "module-5", "module-11", "module-7", "module-6"],
        "module_focus": {
            "module-7": "Фокус: регрессия, классификация, кластеризация",
            "module-5": "Фокус: гипотезы, A/B тесты, распределения",
            "module-6": "Фокус: проекты с ML"
        }
    },
    {
        "id": "ml-engineer",
        "number": 4,
        "title": "ML Engineer",
        "subtitle": "Внедряет модели в продакшн",
        "icon": "⚙️",
        "color": "#EC4899",
        "description": "Специалист по внедрению моделей машинного обучения в продакшн. Оптимизирует, масштабирует и обеспечивает стабильную работу ML-систем.",
        "modules": ["module-0", "module-2", "module-9", "module-25", "module-3", "module-4", "module-5", "module-7", "module-10", "module-6"],
        "module_focus": {
            "module-9": "Фокус: production-ready код, паттерны проектирования",
            "module-10": "Фокус: PyTorch, CNN, оптимизация моделей",
            "module-7": "Фокус: ансамбли, тюнинг гиперпараметров",
            "module-6": "Фокус: end-to-end ML проекты"
        }
    },
    {
        "id": "ai-engineer",
        "number": 5,
        "title": "AI Engineer",
        "subtitle": "Строит AI-системы и продукты",
        "icon": "🤖",
        "color": "#06B6D4",
        "description": "Специалист по созданию полноценных AI-систем, включая LLM, интеграции и AI-продукты. Работает с нейросетями, NLP и современными AI-фреймворками.",
        "modules": ["module-0", "module-2", "module-9", "module-25", "module-3", "module-7", "module-10", "module-12", "module-13"],
        "module_focus": {
            "module-9": "Фокус: архитектура AI-систем",
            "module-10": "Фокус: NLP, embeddings, трансформеры",
            "module-7": "Фокус: основы ML для понимания AI",
            "module-12": "Фокус: интеграция AI в workflow, Telegram-боты",
            "module-13": "Фокус: RAG, AI-агенты, Workflows, продакшн API"
        }
    },
    {
        "id": "ai-architect",
        "number": 6,
        "title": "AI Architect",
        "subtitle": "Проектирует архитектуру AI-решений",
        "icon": "🏛️",
        "color": "#EF4444",
        "description": "Старший специалист, проектирующий архитектуру AI-решений и систем. Объединяет знания всех предыдущих ролей для создания масштабируемых и надёжных AI-платформ.",
        "modules": ["module-0", "module-2", "module-9", "module-25", "module-3", "module-4", "module-5", "module-11", "module-7", "module-10", "module-12", "module-13", "module-6"],
        "module_focus": {
            "module-9": "Фокус: паттерны проектирования, SOLID",
            "module-10": "Фокус: архитектура нейросетей",
            "module-7": "Фокус: выбор моделей, сравнение подходов",
            "module-12": "Фокус: оркестрация, масштабируемые пайплайны",
            "module-13": "Фокус: проектирование AI-систем, мульти-тенант"
        }
    },
]


# ============================================================
# Helper functions
# ============================================================

def get_course_stats():
    total_lessons = sum(len(m["lessons"]) for m in MODULES)
    total_minutes = sum(l["duration_min"] for m in MODULES for l in m["lessons"])
    total_hours = total_minutes / 60
    total_weeks = sum(m["estimated_weeks"] for m in MODULES)
    return {"total_lessons": total_lessons, "total_minutes": total_minutes, "total_hours": round(total_hours, 1), "total_weeks": total_weeks, "total_modules": len(MODULES)}


def get_track_by_id(track_id):
    for track in CAREER_TRACKS:
        if track["id"] == track_id:
            return track
    return None


def get_module_by_id(module_id):
    for module in MODULES:
        if module["id"] == module_id:
            return module
    return None


def get_tracks_for_module(module_id):
    return [t for t in CAREER_TRACKS if module_id in t["modules"]]
