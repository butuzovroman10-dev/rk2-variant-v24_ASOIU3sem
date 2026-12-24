"""Модели данных и запросы для рубежного контроля №2, вариант В-24."""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True, slots=True)
class Chapter:
    """Глава книги — сторона связи «многие»."""

    id: int
    title: str
    pages_count: int
    book_id: int


@dataclass(frozen=True, slots=True)
class Book:
    """Книга — сторона связи «один»."""

    id: int
    title: str


@dataclass(frozen=True, slots=True)
class BookChapter:
    """Связь книги и главы для отношения «многие-ко-многим»."""

    book_id: int
    chapter_id: int


@dataclass(frozen=True, slots=True)
class ChapterBook:
    """Результат соединения главы с книгой."""

    chapter_title: str
    pages_count: int
    book_title: str
    book_id: int


@dataclass(frozen=True, slots=True)
class BookMinPages:
    """Минимальное количество страниц среди глав книги."""

    book_title: str
    min_pages: int


def create_sample_data() -> tuple[list[Book], list[Chapter], list[BookChapter]]:
    """Возвращает исходные данные из рубежного контроля №1."""

    books = [
        Book(1, "Архитектура ЭВМ"),
        Book(2, "Алгоритмы и структуры данных"),
        Book(3, "Паттерны проектирования"),
        Book(11, "Архитектура распределенных систем"),
        Book(22, "Алгоритмы оптимизации"),
        Book(33, "Паттерны микросервисов"),
    ]
    chapters = [
        Chapter(1, "Анализ производительности процессоров", 45, 1),
        Chapter(2, "Асимптотический анализ сложности", 28, 2),
        Chapter(3, "Фабричный метод и абстрактная фабрика", 18, 3),
        Chapter(4, "Адаптер и фасад", 24, 3),
        Chapter(5, "Одиночка и прототип", 12, 3),
    ]
    books_chapters = [
        BookChapter(1, 1),
        BookChapter(2, 2),
        BookChapter(3, 3),
        BookChapter(3, 4),
        BookChapter(3, 5),
        BookChapter(11, 1),
        BookChapter(22, 2),
        BookChapter(33, 3),
        BookChapter(33, 4),
        BookChapter(33, 5),
    ]
    return books, chapters, books_chapters


def join_one_to_many(
    books: Iterable[Book], chapters: Iterable[Chapter]
) -> list[ChapterBook]:
    """Соединяет книги и главы по Chapter.book_id."""

    chapter_list = list(chapters)
    return [
        ChapterBook(chapter.title, chapter.pages_count, book.title, book.id)
        for book in books
        for chapter in chapter_list
        if chapter.book_id == book.id
    ]


def join_many_to_many(
    books: Iterable[Book],
    chapters: Iterable[Chapter],
    books_chapters: Iterable[BookChapter],
) -> list[ChapterBook]:
    """Соединяет книги и главы через таблицу связей."""

    books_by_id = {book.id: book for book in books}
    chapters_by_id = {chapter.id: chapter for chapter in chapters}
    result = []

    for relation in books_chapters:
        book = books_by_id.get(relation.book_id)
        chapter = chapters_by_id.get(relation.chapter_id)
        if book is not None and chapter is not None:
            result.append(
                ChapterBook(chapter.title, chapter.pages_count, book.title, book.id)
            )

    return result


def find_chapters_starting_with_a(
    records: Iterable[ChapterBook],
) -> list[ChapterBook]:
    """Задание В1: выбирает главы, названия которых начинаются с «А»."""

    return [
        record
        for record in records
        if record.chapter_title.casefold().startswith("а")
    ]


def sort_books_by_min_chapter_pages(
    books: Iterable[Book], records: Iterable[ChapterBook]
) -> list[BookMinPages]:
    """Задание В2: сортирует книги по минимальному объёму их глав."""

    record_list = list(records)
    result = []

    for book in books:
        pages = [
            record.pages_count
            for record in record_list
            if record.book_id == book.id
        ]
        if pages:
            result.append(BookMinPages(book.title, min(pages)))

    return sorted(result, key=lambda item: item.min_pages)


def sort_many_to_many(
    records: Iterable[ChapterBook],
) -> list[ChapterBook]:
    """Задание В3: сортирует связи по названию главы, затем книги."""

    return sorted(
        records,
        key=lambda record: (
            record.chapter_title.casefold(),
            record.book_title.casefold(),
        ),
    )
