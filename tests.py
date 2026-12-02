import pytest

from main import BooksCollector

class TestBooksCollector:

    # __init__

    def test_init_favorites_is_empty_list(self, collector):
        assert collector.get_list_of_favorites_books() == []

    # add_new_book

    def test_add_new_book_add_one_book_book_added(self, collector):
        collector.add_new_book('Идиот')
        assert 'Идиот' in collector.get_books_genre()

    def test_add_new_book_add_two_books_both_added(self, collector):
        collector.add_new_book('Идиот')
        collector.add_new_book('Чайка')
        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize('name', ['А', 'А' * 2, 'А' * 39, 'А' * 40])
    def test_add_new_book_valid_name_length_book_added(self, collector, name):
        collector.add_new_book(name)
        assert name in collector.get_books_genre()

    # set_book_genre

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_valid_genre_is_set(self, collector, genre):
        collector.add_new_book('Идиот')
        collector.set_book_genre('Идиот', genre)
        assert collector.get_book_genre('Идиот') == genre

    # get_book_genre

    def test_get_book_genre_new_book_returns_empty_string(self, collector):
        collector.add_new_book('Идиот')
        assert collector.get_book_genre('Идиот') == ''

    # get_books_with_specific_genre

    def test_get_books_with_specific_genre_returns_only_books_of_this_genre(self, collector):
        collector.add_new_book('Идиот')
        collector.add_new_book('Война миров')
        collector.add_new_book('Солярис')
        collector.set_book_genre('Идиот', 'Комедии')
        collector.set_book_genre('Война миров', 'Фантастика')
        collector.set_book_genre('Солярис', 'Фантастика')
        assert collector.get_books_with_specific_genre('Фантастика') == ['Война миров', 'Солярис']

    # get_books_genre

    def test_get_books_genre_returns_books_with_genres(self, collector):
        collector.add_new_book('Идиот')
        collector.add_new_book('Чайка')
        collector.set_book_genre('Идиот', 'Комедии')
        assert collector.get_books_genre() == {'Идиот': 'Комедии', 'Чайка': ''}

    # add_book_in_favorites

    def test_add_book_in_favorites_existing_book_added(self, collector):
        collector.add_new_book('Идиот')
        collector.add_book_in_favorites('Идиот')
        assert collector.get_list_of_favorites_books() == ['Идиот']

    # delete_book_from_favorites

    def test_delete_book_from_favorites_book_removed(self, collector):
        collector.add_new_book('Идиот')
        collector.add_book_in_favorites('Идиот')
        collector.delete_book_from_favorites('Идиот')
        assert collector.get_list_of_favorites_books() == []

    # get_list_of_favorites_books

    def test_get_list_of_favorites_books_returns_books_in_adding_order(self, collector):
        for name in ['Идиот', 'Чайка', 'Солярис']:
            collector.add_new_book(name)
        collector.add_book_in_favorites('Идиот')
        collector.add_book_in_favorites('Чайка')
        assert collector.get_list_of_favorites_books() == ['Идиот', 'Чайка']
 
    # get_books_for_children

    @pytest.mark.parametrize('genre', ['Ужасы', 'Детективы'])
    def test_get_books_for_children_age_rating_genre_excluded(self, collector, genre):
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', genre)
        assert collector.get_books_for_children() == []