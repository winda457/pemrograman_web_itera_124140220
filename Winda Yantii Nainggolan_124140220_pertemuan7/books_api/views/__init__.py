# Import views to register them
from .default import home  # noqa: F401
from .category import (  # noqa: F401
    get_categories,
    create_category,
    get_category,
    update_category,
    delete_category,
    get_category_books,
)
from .book import (  # noqa: F401
    get_books,
    create_book,
    get_book,
    update_book,
    delete_book,
)
