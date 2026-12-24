"""Модульные тесты для заданий В1–В3 рубежного контроля №1."""

import unittest

from library import (
    create_sample_data,
    find_chapters_starting_with_a,
    join_many_to_many,
    join_one_to_many,
    sort_books_by_min_chapter_pages,
    sort_many_to_many,
)


class LibraryQueriesTests(unittest.TestCase):
    """Проверка запросов после выделения логики из консольного интерфейса."""

    def setUp(self) -> None:
        self.books, self.chapters, self.books_chapters = create_sample_data()
        self.one_to_many = join_one_to_many(self.books, self.chapters)
        self.many_to_many = join_many_to_many(
            self.books, self.chapters, self.books_chapters
        )

    def test_v1_returns_only_chapters_starting_with_a(self) -> None:
        """В1: возвращаются все три подходящие главы и названия их книг."""

        result = find_chapters_starting_with_a(self.one_to_many)

        self.assertEqual(
            [
                (
                    "Анализ производительности процессоров",
                    "Архитектура ЭВМ",
                ),
                (
                    "Асимптотический анализ сложности",
                    "Алгоритмы и структуры данных",
                ),
                ("Адаптер и фасад", "Паттерны проектирования"),
            ],
            [(item.chapter_title, item.book_title) for item in result],
        )

    def test_v2_sorts_books_by_minimum_chapter_pages(self) -> None:
        """В2: книги без глав исключены, остальные отсортированы по минимуму."""

        result = sort_books_by_min_chapter_pages(self.books, self.one_to_many)

        self.assertEqual(
            [
                ("Паттерны проектирования", 12),
                ("Алгоритмы и структуры данных", 28),
                ("Архитектура ЭВМ", 45),
            ],
            [(item.book_title, item.min_pages) for item in result],
        )

    def test_v3_sorts_all_many_to_many_relations(self) -> None:
        """В3: все десять связей отсортированы по главе и названию книги."""

        result = sort_many_to_many(self.many_to_many)

        self.assertEqual(10, len(result))
        self.assertEqual(
            [
                ("Адаптер и фасад", "Паттерны микросервисов"),
                ("Адаптер и фасад", "Паттерны проектирования"),
                (
                    "Анализ производительности процессоров",
                    "Архитектура распределенных систем",
                ),
                ("Анализ производительности процессоров", "Архитектура ЭВМ"),
                ("Асимптотический анализ сложности", "Алгоритмы и структуры данных"),
                ("Асимптотический анализ сложности", "Алгоритмы оптимизации"),
                ("Одиночка и прототип", "Паттерны микросервисов"),
                ("Одиночка и прототип", "Паттерны проектирования"),
                (
                    "Фабричный метод и абстрактная фабрика",
                    "Паттерны микросервисов",
                ),
                (
                    "Фабричный метод и абстрактная фабрика",
                    "Паттерны проектирования",
                ),
            ],
            [(item.chapter_title, item.book_title) for item in result],
        )


if __name__ == "__main__":
    unittest.main()
