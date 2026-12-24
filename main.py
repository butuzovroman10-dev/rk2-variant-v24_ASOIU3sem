"""Консольный интерфейс программы рубежного контроля №2."""

from library import (
    create_sample_data,
    find_chapters_starting_with_a,
    join_many_to_many,
    join_one_to_many,
    sort_books_by_min_chapter_pages,
    sort_many_to_many,
)


def main() -> None:
    """Формирует и выводит результаты заданий В1–В3."""

    books, chapters, books_chapters = create_sample_data()
    one_to_many = join_one_to_many(books, chapters)
    many_to_many = join_many_to_many(books, chapters, books_chapters)

    print("=== Задание В1 ===")
    for item in find_chapters_starting_with_a(one_to_many):
        print(f'Глава: "{item.chapter_title}" | Книга: "{item.book_title}"')

    print("\n=== Задание В2 ===")
    for item in sort_books_by_min_chapter_pages(books, one_to_many):
        print(
            f'Книга: "{item.book_title}" | '
            f"Мин. страниц в главе: {item.min_pages}"
        )

    print("\n=== Задание В3 ===")
    for item in sort_many_to_many(many_to_many):
        print(
            f'Глава: "{item.chapter_title}" ({item.pages_count} стр.) '
            f'---> Книга: "{item.book_title}"'
        )


if __name__ == "__main__":
    main()
