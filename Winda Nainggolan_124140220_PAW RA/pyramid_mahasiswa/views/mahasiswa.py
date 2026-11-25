import datetime

from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config
from sqlalchemy.exc import IntegrityError

from ..models import Mahasiswa

PESAN_TANGGAL = 'Format tanggal lahir tidak valid. Gunakan format YYYY-MM-DD'
PESAN_JSON = 'Body request harus berupa objek JSON'
PESAN_DUPLIKAT = 'NIM sudah digunakan'
FIELD_WAJIB = ['nim', 'nama', 'jurusan']
BATAS_INTEGER = 2147483647  # nilai maksimum Integer PostgreSQL


def error_response(kelas_error, pesan):
    """Membuat response error berformat JSON."""
    return kelas_error(json_body={'error': pesan},
                       content_type='application/json')


def cari_mahasiswa(request):
    """Ambil mahasiswa berdasarkan ID di URL, None jika tidak ada."""
    try:
        mahasiswa_id = int(request.matchdict['id'])
    except ValueError:
        return None
    if not 0 < mahasiswa_id <= BATAS_INTEGER:
        return None
    return request.dbsession.query(Mahasiswa).filter_by(
        id=mahasiswa_id).first()


def tidak_ditemukan(request):
    mahasiswa_id = request.matchdict['id']
    return error_response(
        HTTPNotFound,
        f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan')


def baca_json(request):
    """Ambil body request sebagai dictionary, None jika tidak valid."""
    try:
        data = request.json_body
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def teks_valid(nilai):
    return isinstance(nilai, str) and '\x00' not in nilai


def validasi(data):
    """Validasi field yang dikirim.

    Mengembalikan tuple (data_bersih, pesan_error).
    """
    bersih = {}
    for field in FIELD_WAJIB:
        if field in data:
            nilai = data[field]
            if not teks_valid(nilai) or not nilai.strip():
                return None, f'Field {field} harus berupa teks dan terisi'
            bersih[field] = nilai.strip()

    if 'alamat' in data:
        alamat = data['alamat']
        if alamat is not None and not teks_valid(alamat):
            return None, 'Field alamat harus berupa teks'
        bersih['alamat'] = alamat

    if 'tanggal_lahir' in data:
        nilai = data['tanggal_lahir']
        try:
            bersih['tanggal_lahir'] = (
                datetime.date.fromisoformat(nilai) if nilai else None)
        except (TypeError, ValueError):
            return None, PESAN_TANGGAL

    return bersih, None


def simpan(request):
    """Kirim perubahan ke database. False jika NIM duplikat."""
    try:
        request.dbsession.flush()
    except IntegrityError:
        request.tm.doom()  # batalkan transaksi
        return False
    return True


@view_config(route_name='mahasiswa_list', renderer='json')
def mahasiswa_list(request):
    """Mengambil semua data mahasiswa."""
    mahasiswas = request.dbsession.query(Mahasiswa).order_by(
        Mahasiswa.id.asc()).all()
    return {'mahasiswas': [m.to_dict() for m in mahasiswas]}


@view_config(route_name='mahasiswa_detail', renderer='json')
def mahasiswa_detail(request):
    """Melihat detail satu mahasiswa."""
    mahasiswa = cari_mahasiswa(request)
    if mahasiswa is None:
        return tidak_ditemukan(request)
    return {'mahasiswa': mahasiswa.to_dict()}


@view_config(route_name='mahasiswa_add', request_method='POST',
             renderer='json')
def mahasiswa_add(request):
    """Menambahkan mahasiswa baru dari payload JSON."""
    data = baca_json(request)
    if data is None:
        return error_response(HTTPBadRequest, PESAN_JSON)

    for field in FIELD_WAJIB:
        if not data.get(field):
            return error_response(
                HTTPBadRequest, f'Field {field} wajib diisi!')

    bersih, pesan = validasi(data)
    if pesan:
        return error_response(HTTPBadRequest, pesan)

    mahasiswa = Mahasiswa(**bersih)
    request.dbsession.add(mahasiswa)
    # flush agar ID dari database langsung terisi
    if not simpan(request):
        return error_response(HTTPBadRequest, PESAN_DUPLIKAT)

    return {'success': True, 'mahasiswa': mahasiswa.to_dict()}


@view_config(route_name='mahasiswa_update', request_method='PUT',
             renderer='json')
def mahasiswa_update(request):
    """Mengubah data mahasiswa berdasarkan ID."""
    mahasiswa = cari_mahasiswa(request)
    if mahasiswa is None:
        return tidak_ditemukan(request)

    data = baca_json(request)
    if data is None:
        return error_response(HTTPBadRequest, PESAN_JSON)

    bersih, pesan = validasi(data)
    if pesan:
        return error_response(HTTPBadRequest, pesan)
    if not bersih:
        return error_response(
            HTTPBadRequest, 'Tidak ada field yang bisa diperbarui')

    for field, nilai in bersih.items():
        setattr(mahasiswa, field, nilai)
    if not simpan(request):
        return error_response(HTTPBadRequest, PESAN_DUPLIKAT)

    return {'success': True, 'mahasiswa': mahasiswa.to_dict()}


@view_config(route_name='mahasiswa_delete', request_method='DELETE',
             renderer='json')
def mahasiswa_delete(request):
    """Menghapus mahasiswa berdasarkan ID."""
    mahasiswa = cari_mahasiswa(request)
    if mahasiswa is None:
        return tidak_ditemukan(request)

    request.dbsession.delete(mahasiswa)
    mahasiswa_id = request.matchdict['id']
    return {
        'success': True,
        'message': f'Mahasiswa dengan ID {mahasiswa_id} berhasil dihapus',
    }
