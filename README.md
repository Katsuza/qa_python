# qa_python

Описание тестов, реализованных для покрытия всех методов класса BooksCollector:

1. test_add_new_book_add_two_books

Проверяет, что при добавлении двух книг метод add_new_book корректно сохраняет обе записи в словаре books_genre.

2. test_add_new_book_names_length_between_one_and_40_chars

Параметризованный тест.
Проверяет, что книги с именем длиной от 1 до 40 символов успешно добавляются в коллекцию.

3. test_add_new_book_name_more_than_40chars_failed

Проверяет, что книга с названием длиннее 40 символов не добавляется в коллекцию.

4. test_set_book_genre_existing_genre_added

Проверяет корректную установку жанра книги методом set_book_genre, если жанр присутствует в списке допустимых.

5. test_get_book_genre_returns_genre

Проверяет, что метод get_book_genre возвращает корректный жанр, установленный для книги.

6. test_get_books_with_specific_genre

Проверяет, что метод get_books_with_specific_genre возвращает список книг, соответствующих переданному жанру.

7. test_get_books_genre_returns_books_genre

Проверяет, что метод get_books_genre возвращает правильный словарь с названиями книг и их жанрами.

8. test_get_books_for_children_book_not_in_age_rating_added

Проверяет, что метод get_books_for_children возвращает только книги, чьи жанры не входят в возрастные ограничения (genre_age_rating).

9. test_add_book_in_favorites_new_book_added

Проверяет, что добавление книги в избранное выполняется корректно, если книга есть в общем списке.

10. test_add_book_in_favorites_already_added_book_not_added

Проверяет, что повторное добавление одной и той же книги в избранное не дублирует её.

11. test_delete_book_from_favorites_book_inlist_deleted

Проверяет корректность удаления книги из списка избранного методом delete_book_from_favorites.

12. test_get_list_of_favorites_books_returns_favorites

Проверяет, что метод get_list_of_favorites_books возвращает корректный список избранных книг.