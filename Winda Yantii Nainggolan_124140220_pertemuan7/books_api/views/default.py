from pyramid.view import view_config


@view_config(route_name='home', request_method='GET', renderer='json')
def home(request):
    return {'status': 'ok', 'service': 'BooksAPI'}
