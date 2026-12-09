from pyramid.view import view_config
from pyramid.httpexceptions import HTTPBadRequest, HTTPConflict, HTTPNoContent

from ..services.category import CategoryService
from ..services.book import BookService
from ..schemas.category import (
    CategorySchema,
    CategoryCreateSchema,
    CategoryUpdateSchema,
)
from ..schemas.book import BookSchema
from .utils import parse_json, load_or_400, not_found


def _get_active_category_or_404(request):
    category_id = int(request.matchdict['id'])
    category = CategoryService.get_category_by_id(request.dbsession, category_id)
    if not category or not category.is_active:
        raise not_found('Category')
    return category


@view_config(route_name='api_v1.categories', request_method='GET', renderer='json')
def get_categories(request):
    """Ambil semua kategori aktif."""
    categories = CategoryService.get_all_categories(request.dbsession)
    return CategorySchema(many=True).dump(categories)


@view_config(route_name='api_v1.categories', request_method='POST', renderer='json')
def create_category(request):
    """Buat kategori baru."""
    data = load_or_400(CategoryCreateSchema(), parse_json(request))

    if CategoryService.get_category_by_name(request.dbsession, data['name']):
        raise HTTPBadRequest(
            json={'errors': {'name': ['Category with this name already exists']}}
        )

    category = CategoryService.create_category(request.dbsession, data)
    request.response.status = 201
    return CategorySchema().dump(category)


@view_config(route_name='api_v1.category', request_method='GET', renderer='json')
def get_category(request):
    """Ambil detail satu kategori."""
    return CategorySchema().dump(_get_active_category_or_404(request))


@view_config(route_name='api_v1.category', request_method='PUT', renderer='json')
def update_category(request):
    """Perbarui kategori (parsial)."""
    category = _get_active_category_or_404(request)
    data = load_or_400(CategoryUpdateSchema(), parse_json(request))

    new_name = data.get('name')
    if new_name and new_name != category.name:
        if CategoryService.get_category_by_name(request.dbsession, new_name):
            raise HTTPBadRequest(
                json={'errors': {'name': ['Category with this name already exists']}}
            )

    updated = CategoryService.update_category(request.dbsession, category, data)
    return CategorySchema().dump(updated)


@view_config(route_name='api_v1.category', request_method='DELETE')
def delete_category(request):
    """Soft delete kategori. Ditolak (409) jika masih punya buku aktif."""
    category = _get_active_category_or_404(request)

    if CategoryService.count_active_books(request.dbsession, category) > 0:
        raise HTTPConflict(
            json={'errors': {'detail': ['Category still has active books']}}
        )

    CategoryService.delete_category(request.dbsession, category)
    return HTTPNoContent()


@view_config(route_name='api_v1.category_books', request_method='GET', renderer='json')
def get_category_books(request):
    """Ambil semua buku aktif milik sebuah kategori."""
    category = _get_active_category_or_404(request)
    books = BookService.get_books_by_category(request.dbsession, category.id)
    return BookSchema(many=True).dump(books)
