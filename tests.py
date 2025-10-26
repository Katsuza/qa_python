from main import BooksCollector
import pytest

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2 
        # Тут в прекоде была ошибка, ведь у нас нет такоего метода в классе. Поэтому исправил на более корректный вариант
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    @pytest.mark.parametrize('book_name', ['c', 'c'*20, 'c'*39, 'c'*40])
    def test_add_new_book_names_length_between_one_and_40_chars(self, book_name):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        
        assert book_name in collector.books_genre

    def test_add_new_book_name_more_than_40chars_failed(self):
        collector = BooksCollector()
        collector.add_new_book('Это название книги, в котором больше 40 символов')

        assert len(collector.books_genre) == 0

    def test_set_book_genre_existing_genre_added(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.set_book_genre('Икнвизитор Эйзенхорн', 'Фантастика')

        assert collector.books_genre['Икнвизитор Эйзенхорн'] == 'Фантастика'

    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.set_book_genre('Икнвизитор Эйзенхорн', 'Фантастика')
        collector.add_new_book('Сияние')
        collector.set_book_genre('Сияние', 'Ужасы')

        assert 'Сияние' in collector.get_books_with_specific_genre('Ужасы') 
    
    def test_add_book_in_favorites_new_book_added(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.add_book_in_favorites('Икнвизитор Эйзенхорн')

        assert len(collector.favorites) == 1 and 'Икнвизитор Эйзенхорн' in collector.favorites
    
    def test_add_book_in_favorites_already_added_book_not_added(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.add_book_in_favorites('Икнвизитор Эйзенхорн')
        collector.add_book_in_favorites('Икнвизитор Эйзенхорн')

        assert len(collector.favorites) == 1

    def test_delete_book_from_favorites_book_inlist_deleted(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.add_book_in_favorites('Икнвизитор Эйзенхорн')
        collector.delete_book_from_favorites('Икнвизитор Эйзенхорн')

        assert len(collector.favorites) == 0

    def test_get_list_of_favorites_books_returns_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.add_book_in_favorites('Икнвизитор Эйзенхорн')
        test_favorites = collector.get_list_of_favorites_books()

        assert ['Икнвизитор Эйзенхорн'] == test_favorites
    
    def test_get_book_genre_returns_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.set_book_genre('Икнвизитор Эйзенхорн', 'Фантастика')

        assert collector.get_book_genre('Икнвизитор Эйзенхорн') == 'Фантастика'
    
    def test_get_books_for_children_book_not_in_age_rating_added(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.add_new_book('Сияние')
        collector.set_book_genre('Икнвизитор Эйзенхорн', 'Фантастика')
        collector.set_book_genre('Сияние', 'Ужасы')
        books_for_children = collector.get_books_for_children()

        assert len(books_for_children) == 1 and 'Икнвизитор Эйзенхорн' in books_for_children
    
    def test_get_books_genre_returns_books_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Икнвизитор Эйзенхорн')
        collector.set_book_genre('Икнвизитор Эйзенхорн', 'Фантастика')

        assert collector.get_books_genre() == {'Икнвизитор Эйзенхорн': 'Фантастика'}
