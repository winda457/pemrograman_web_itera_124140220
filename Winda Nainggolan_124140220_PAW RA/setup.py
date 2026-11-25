from setuptools import find_packages, setup

requires = [
    'alembic',
    'plaster_pastedeploy',
    'psycopg2-binary',
    'pyramid',
    'pyramid_debugtoolbar',
    'pyramid_tm',
    'setuptools<81',  # Pyramid 2.0 masih memakai pkg_resources
    'SQLAlchemy<2.1',
    'transaction',
    'waitress',
    'zope.sqlalchemy',
]

setup(
    name='pyramid_mahasiswa',
    version='0.0',
    description='RESTful API Mahasiswa dan Matakuliah',
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=requires,
    entry_points={
        'paste.app_factory': [
            'main = pyramid_mahasiswa:main',
        ],
    },
)
