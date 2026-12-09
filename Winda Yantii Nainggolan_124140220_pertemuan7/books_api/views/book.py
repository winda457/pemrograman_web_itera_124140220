from pyramid.view import view_config
from pyramid.httpexceptions import HTTPBadRequest, HTTPNoContent

from ..services.book import BookService
from ..services.category import CategoryService
from ..schemas.book import BookSchema, BookCreateSchema, BookUpdateSchema
from .utils import parse_json, load_or_400, not_found


def _ensure_category_valid(request, category_id):
    """Pastikan category_id menunjuk kategori yang ada & aktif."""
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if not category or not category.is_active:
        raise HTTPBadRequest(json={'errors': {'category_id': ['Category does not exist']}})


def _get_active_book_or_404(request):
    book_id = int(request.matchdict['id'])
    book = BookService.get_book_by_id(request.dbsession, book_id)
    if not book or not book.is_active:
        raise not_found('Book')
    return book


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def get_books(request):
    """Ambil semua buku aktif. Query opsional: ?category_id=1&search=python"""
    category_id = request.params.get('category_id')
    if category_id is not None:
        try:
            category_id = int(category_id)
        except ValueError:
            raise HTTPBadRequest(
                json={'errors': {'category_id': ['Must be an integer']}}
            )
    search = request.params.get('search')
    books = BookService.get_all_books(request.dbsession, category_id, search)
    return BookSchema(many=True).dump(books)


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    """Buat buku baru."""
    data = load_or_400(BookCreateSchema(), parse_json(request))

    _ensure_category_valid(request, data['category_id'])

    if BookService.get_book_by_isbn(request.dbsession, data['isbn']):
        raise HTTPBadRequest(
            json={'errors': {'isbn': ['Book with this ISBN already exists']}}
        )

    book = BookService.create_book(request.dbsession, data)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    """Ambil detail satu buku (beserta kategorinya)."""
    return BookSchema().dump(_get_active_book_or_404(request))


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    """Perbarui buku (parsial)."""
    book = _get_active_book_or_404(request)
    data = load_or_400(BookUpdateSchema(), parse_json(request))

    if 'category_id' in data:
        _ensure_category_valid(request, data['category_id'])

    updated = BookService.update_book(request.dbsession, book, data)
    # refresh agar relasi category mengikuti category_id terbaru
    request.dbsession.refresh(updated)
    return BookSchema().dump(updated)


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    """Soft delete buku."""
    book = _get_active_book_or_404(request)
    BookService.delete_book(request.dbsession, book)
    return HTTPNoContent()
