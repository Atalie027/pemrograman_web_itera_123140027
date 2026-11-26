import argparse
import sys
from datetime import date

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models
from ..models.matakuliah import Matakuliah


def seed_mymodel(dbsession):
    """Data bawaan template (dipakai halaman home)."""
    ada = (dbsession.query(models.MyModel)
           .filter_by(name='one').first())
    if ada is None:
        dbsession.add(models.MyModel(name='one', value=1))


def seed_mahasiswa(dbsession):
    """Seeding data awal mahasiswa (dilewati jika NIM sudah ada)."""
    data_awal = [
        ('12345', 'Budi Santoso', 'Teknik Informatika',
         date(2000, 5, 15), 'Jl. Merdeka No. 123, Bandung'),
        ('54321', 'Siti Aminah', 'Sistem Informasi',
         date(2001, 8, 22), 'Jl. Mawar No. 45, Jakarta'),
    ]
    for nim, nama, jurusan, tanggal_lahir, alamat in data_awal:
        ada = (dbsession.query(models.Mahasiswa)
               .filter_by(nim=nim).first())
        if ada is None:
            dbsession.add(models.Mahasiswa(
                nim=nim, nama=nama, jurusan=jurusan,
                tanggal_lahir=tanggal_lahir, alamat=alamat))


def seed_matakuliah(dbsession):
    """Seeding data awal matakuliah (dilewati jika kode_mk sudah ada)."""
    data_awal = [
        ('IF2110', 'Pemrograman Web', 3, 3),
        ('IF3140', 'Basis Data', 4, 5),
        ('IF2210', 'Algoritma dan Struktur Data', 4, 3),
    ]
    for kode_mk, nama_mk, sks, semester in data_awal:
        ada = (dbsession.query(Matakuliah)
               .filter_by(kode_mk=kode_mk).first())
        if ada is None:
            dbsession.add(Matakuliah(
                kode_mk=kode_mk, nama_mk=nama_mk,
                sks=sks, semester=semester))


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        help='Configuration file, e.g., development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            seed_mymodel(dbsession)
            seed_mahasiswa(dbsession)
            seed_matakuliah(dbsession)
            print("Berhasil memasukkan data seeding awal "
                  "(mahasiswa dan matakuliah)!")
    except OperationalError:
        print("Pyramid gagal terhubung ke database SQL.")
        print("Pastikan service PostgreSQL berjalan dan connection string "
              "di development.ini benar, serta migrasi Alembic sudah "
              "dijalankan (alembic upgrade head).")


if __name__ == '__main__':
    main()
