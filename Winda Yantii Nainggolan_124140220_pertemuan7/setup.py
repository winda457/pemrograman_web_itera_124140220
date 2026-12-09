import os
from setuptools import find_packages, setup

here = os.path.abspath(os.path.dirname(__file__))

requires = [
    'pyramid>=2.0.2',
    'pyramid-debugtoolbar>=4.12',
    'pyramid_tm',
    'pyramid_retry',
    'waitress>=3.0.0',
    'plaster_pastedeploy',
    'sqlalchemy>=2.0.31',
    'zope.sqlalchemy',
    'transaction',
    'psycopg2-binary>=2.9.10',
    'alembic>=1.13.0',
    'marshmallow>=3.19.0,<4.0.0',
    'python-dotenv>=1.0.0',
]

tests_require = [
    'webtest>=3.0.0',
    'pytest>=7.4.0',
]

setup(
    name='books_api',
    version='0.0',
    description='BooksAPI - REST API Manajemen Buku (Pertemuan 7 PAW)',
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Pyramid',
        'Topic :: Internet :: WWW/HTTP :: WSGI :: Application',
    ],
    author='',
    author_email='',
    url='',
    keywords='web pyramid pylons',
    packages=find_packages(exclude=['tests']),
    include_package_data=True,
    zip_safe=False,
    extras_require={'testing': tests_require},
    install_requires=requires,
    entry_points={
        'paste.app_factory': ['main = books_api:main'],
        'console_scripts': ['initialize_books_api_db = books_api.scripts.initialize_db:main'],
    },
)
