import argparse
import sys
from datetime import date

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models


def setup_models(dbsession):
    """Menambahkan data awal. Data yang sudah ada akan dilewati."""
    daftar_mahasiswa = [
        models.Mahasiswa(
            nim='12345',
            nama='Budi Santoso',
            jurusan='Teknik Informatika',
            tanggal_lahir=date(2000, 5, 15),
            alamat='Jl. Merdeka No. 123, Bandung',
        ),
        models.Mahasiswa(
            nim='54321',
            nama='Siti Aminah',
            jurusan='Sistem Informasi',
            tanggal_lahir=date(2001, 8, 22),
            alamat='Jl. Mawar No. 45, Jakarta',
        ),
    ]
    for mahasiswa in daftar_mahasiswa:
        query = dbsession.query(models.Mahasiswa)
        if query.filter_by(nim=mahasiswa.nim).first() is None:
            dbsession.add(mahasiswa)

    daftar_matakuliah = [
        models.Matakuliah(kode_mk='IF2110', nama_mk='Pemrograman Web',
                          sks=3, semester=3),
        models.Matakuliah(kode_mk='IF3140', nama_mk='Basis Data',
                          sks=4, semester=5),
        models.Matakuliah(kode_mk='IF2120', nama_mk='Struktur Data',
                          sks=3, semester=3),
    ]
    for matakuliah in daftar_matakuliah:
        query = dbsession.query(models.Matakuliah)
        if query.filter_by(kode_mk=matakuliah.kode_mk).first() is None:
            dbsession.add(matakuliah)


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        help='File konfigurasi, contoh: development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    try:
        with env['request'].tm:
            setup_models(env['request'].dbsession)
        print('Berhasil memasukkan data seeding awal!')
    except OperationalError:
        print('Pyramid gagal terhubung ke database SQL.')
        print('Pastikan PostgreSQL berjalan dan development.ini benar.')


if __name__ == '__main__':
    main()
