from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config

from ..models import Matakuliah

FIELD_TEKS = ['kode_mk', 'nama_mk']
FIELD_ANGKA = ['sks', 'semester']
FIELD_WAJIB = FIELD_TEKS + FIELD_ANGKA
BATAS_INTEGER = 2147483647  # nilai maksimum Integer PostgreSQL


def error_response(kelas_error, pesan):
    """Membuat response error berformat JSON."""
    return kelas_error(json_body={'error': pesan},
                       content_type='application/json')


def cari_matakuliah(request):
    """Ambil mata kuliah berdasarkan ID di URL, None jika tidak ada."""
    try:
        matakuliah_id = int(request.matchdict['id'])
    except ValueError:
        return None
    if not 0 < matakuliah_id <= BATAS_INTEGER:
        return None
    return request.dbsession.query(Matakuliah).filter_by(
        id=matakuliah_id).first()


def tidak_ditemukan(request):
    matakuliah_id = request.matchdict['id']
    return error_response(
        HTTPNotFound,
        f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan')


def baca_json(request):
    """Ambil body request sebagai dictionary, None jika tidak valid."""
    try:
        data = request.json_body
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def validasi(data):
    """Validasi field yang dikirim.

    Mengembalikan tuple (data_bersih, pesan_error).
    """
    bersih = {}
    for field in FIELD_TEKS:
        if field in data:
            nilai = data[field]
            if (not isinstance(nilai, str) or not nilai.strip()
                    or '\x00' in nilai):
                return None, f'Field {field} harus berupa teks dan terisi'
            bersih[field] = nilai.strip()

    for field in FIELD_ANGKA:
        if field in data:
            nilai = data[field]
            # type() dipakai agar true/false tidak dianggap angka
            if type(nilai) is not int or not 0 < nilai <= BATAS_INTEGER:
                return None, f'Field {field} harus bilangan bulat positif'
            bersih[field] = nilai

    return bersih, None


def kode_sudah_dipakai(request, kode_mk, kecuali_id=None):
    """Cek apakah kode_mk sudah dipakai mata kuliah lain."""
    ada = request.dbsession.query(Matakuliah).filter_by(
        kode_mk=kode_mk).first()
    return ada is not None and ada.id != kecuali_id


# READ ALL
@view_config(route_name='matakuliah_list', request_method='GET',
             renderer='json')
def matakuliah_list(request):
    """Menampilkan seluruh daftar mata kuliah."""
    daftar = request.dbsession.query(Matakuliah).order_by(
        Matakuliah.id.asc()).all()
    return {'matakuliahs': [mk.to_dict() for mk in daftar]}


# READ ONE
@view_config(route_name='matakuliah_detail', request_method='GET',
             renderer='json')
def matakuliah_detail(request):
    """Menampilkan detail mata kuliah berdasarkan ID."""
    matakuliah = cari_matakuliah(request)
    if matakuliah is None:
        return tidak_ditemukan(request)
    return {'matakuliah': matakuliah.to_dict()}


# CREATE
@view_config(route_name='matakuliah_add', request_method='POST',
             renderer='json')
def matakuliah_add(request):
    """Menambahkan data mata kuliah baru."""
    data = baca_json(request)
    if data is None:
        return error_response(
            HTTPBadRequest, 'Body request harus berupa objek JSON')

    for field in FIELD_WAJIB:
        if data.get(field) is None or data.get(field) == '':
            return error_response(
                HTTPBadRequest, f'Field {field} wajib diisi!')

    bersih, pesan = validasi(data)
    if pesan:
        return error_response(HTTPBadRequest, pesan)

    if kode_sudah_dipakai(request, bersih['kode_mk']):
        return error_response(
            HTTPBadRequest, f"Kode {bersih['kode_mk']} sudah digunakan")

    matakuliah = Matakuliah(**bersih)
    request.dbsession.add(matakuliah)
    # flush agar ID dari database langsung terisi
    request.dbsession.flush()

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


# UPDATE
@view_config(route_name='matakuliah_update', request_method='PUT',
             renderer='json')
def matakuliah_update(request):
    """Memperbarui data mata kuliah berdasarkan ID."""
    matakuliah = cari_matakuliah(request)
    if matakuliah is None:
        return tidak_ditemukan(request)

    data = baca_json(request)
    if data is None:
        return error_response(
            HTTPBadRequest, 'Body request harus berupa objek JSON')

    bersih, pesan = validasi(data)
    if pesan:
        return error_response(HTTPBadRequest, pesan)
    if not bersih:
        return error_response(
            HTTPBadRequest, 'Tidak ada field yang bisa diperbarui')

    if 'kode_mk' in bersih and kode_sudah_dipakai(
            request, bersih['kode_mk'], kecuali_id=matakuliah.id):
        return error_response(
            HTTPBadRequest, f"Kode {bersih['kode_mk']} sudah digunakan")

    for field, nilai in bersih.items():
        setattr(matakuliah, field, nilai)

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


# DELETE
@view_config(route_name='matakuliah_delete', request_method='DELETE',
             renderer='json')
def matakuliah_delete(request):
    """Menghapus mata kuliah berdasarkan ID."""
    matakuliah = cari_matakuliah(request)
    if matakuliah is None:
        return tidak_ditemukan(request)

    request.dbsession.delete(matakuliah)
    return {
        'success': True,
        'message': (f"Matakuliah dengan ID {request.matchdict['id']} "
                    'berhasil dihapus'),
    }
