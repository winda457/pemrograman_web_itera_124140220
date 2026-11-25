from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home(request):
    """Halaman utama berisi daftar endpoint."""
    return {
        'message': 'RESTful API Mahasiswa dan Matakuliah',
        'endpoints': ['/api/mahasiswa', '/api/matakuliah'],
    }
