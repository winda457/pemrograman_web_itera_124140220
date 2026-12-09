def includeme(config):
    """Configure routes."""
    config.add_route('home', '/')

    # Categories
    config.add_route('api_v1.categories', '/api/v1/categories')
    config.add_route('api_v1.category', r'/api/v1/categories/{id:\d+}')
    config.add_route('api_v1.category_books', r'/api/v1/categories/{id:\d+}/books')

    # Books
    config.add_route('api_v1.books', '/api/v1/books')
    config.add_route('api_v1.book', r'/api/v1/books/{id:\d+}')
