"""View controller CRUD untuk modul Mahasiswa (RESTful API)."""
import datetime

from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config

from ..models import Mahasiswa


def _tanggal(teks):
    """Mengubah string YYYY-MM-DD menjadi date. ValueError jika salah."""
    return datetime.datetime.fromisoformat(teks).date()


@view_config(route_name='mahasiswa_list', renderer='json')
def mahasiswa_list(request):
    """Mengambil semua data mahasiswa."""
    daftar = (request.dbsession.query(Mahasiswa)
              .order_by(Mahasiswa.id.asc()).all())
    return {'mahasiswas': [m.to_dict() for m in daftar]}


@view_config(route_name='mahasiswa_detail', renderer='json')
def mahasiswa_detail(request):
    """Melihat detail satu mahasiswa berdasarkan ID di URL."""
    mhs_id = request.matchdict['id']
    mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if mhs is None:
        return HTTPNotFound(json_body={
            'error': f'Mahasiswa dengan ID {mhs_id} tidak ditemukan'})
    return {'mahasiswa': mhs.to_dict()}


@view_config(route_name='mahasiswa_add', renderer='json')
def mahasiswa_add(request):
    """Menambahkan mahasiswa baru dari payload JSON."""
    try:
        data = request.json_body
        for field in ('nim', 'nama', 'jurusan'):
            if field not in data or not data[field]:
                return HTTPBadRequest(
                    json_body={'error': f'Field {field} wajib diisi!'})

        tanggal_lahir = None
        if data.get('tanggal_lahir'):
            try:
                tanggal_lahir = _tanggal(data['tanggal_lahir'])
            except ValueError:
                return HTTPBadRequest(json_body={
                    'error': 'Format tanggal lahir tidak valid. '
                             'Gunakan format YYYY-MM-DD'})

        mhs = Mahasiswa(
            nim=data['nim'],
            nama=data['nama'],
            jurusan=data['jurusan'],
            tanggal_lahir=tanggal_lahir,
            alamat=data.get('alamat'),
        )
        request.dbsession.add(mhs)
        # flush agar id hasil autoincrement PostgreSQL langsung terisi
        request.dbsession.flush()
        return {'success': True, 'mahasiswa': mhs.to_dict()}
    except Exception as e:
        return HTTPBadRequest(json_body={'error': str(e)})


@view_config(route_name='mahasiswa_update', renderer='json')
def mahasiswa_update(request):
    """Mengubah data mahasiswa berdasarkan ID."""
    mhs_id = request.matchdict['id']
    mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if mhs is None:
        return HTTPNotFound(json_body={
            'error': f'Mahasiswa dengan ID {mhs_id} tidak ditemukan'})

    try:
        data = request.json_body
        for field in ('nim', 'nama', 'jurusan', 'alamat'):
            if field in data:
                setattr(mhs, field, data[field])

        if 'tanggal_lahir' in data:
            if data['tanggal_lahir']:
                try:
                    mhs.tanggal_lahir = _tanggal(data['tanggal_lahir'])
                except ValueError:
                    return HTTPBadRequest(json_body={
                        'error': 'Format tanggal lahir tidak valid. '
                                 'Gunakan format YYYY-MM-DD'})
            else:
                mhs.tanggal_lahir = None
        return {'success': True, 'mahasiswa': mhs.to_dict()}
    except Exception as e:
        return HTTPBadRequest(json_body={'error': str(e)})


@view_config(route_name='mahasiswa_delete', renderer='json')
def mahasiswa_delete(request):
    """Menghapus mahasiswa berdasarkan ID."""
    mhs_id = request.matchdict['id']
    mhs = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if mhs is None:
        return HTTPNotFound(json_body={
            'error': f'Mahasiswa dengan ID {mhs_id} tidak ditemukan'})
    request.dbsession.delete(mhs)
    return {'success': True,
            'message': f'Mahasiswa dengan ID {mhs_id} berhasil dihapus'}
