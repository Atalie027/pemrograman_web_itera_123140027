"""View controller CRUD untuk modul Matakuliah (RESTful API)."""
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config

from ..models import Matakuliah

FIELD_WAJIB = ('kode_mk', 'nama_mk', 'sks', 'semester')
FIELD_TEKS = ('kode_mk', 'nama_mk')
FIELD_ANGKA = ('sks', 'semester')


def _bad_request(pesan):
    """Membuat response 400 berformat JSON."""
    return HTTPBadRequest(json_body={'error': pesan})


def _not_found(mk_id):
    """Membuat response 404 berformat JSON."""
    return HTTPNotFound(
        json_body={'error': f'Matakuliah dengan ID {mk_id} tidak ditemukan'})


def _ambil_payload(request):
    """Mengambil payload JSON; None jika bukan objek JSON yang valid."""
    try:
        data = request.json_body
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def _validasi(data, wajib_lengkap):
    """
    Memvalidasi payload. Mengembalikan pesan error (str) atau None jika valid.

    - wajib_lengkap=True  : semua field wajib harus ada (untuk POST).
    - wajib_lengkap=False : hanya field yang dikirim divalidasi (PUT).
    """
    if wajib_lengkap:
        for field in FIELD_WAJIB:
            if field not in data or data[field] in (None, ''):
                return f'Field {field} wajib diisi!'

    for field in FIELD_TEKS:
        if field in data:
            nilai = data[field]
            if not isinstance(nilai, str) or not nilai.strip():
                return (f'Field {field} harus berupa teks '
                        'yang tidak kosong')

    for field in FIELD_ANGKA:
        if field in data:
            nilai = data[field]
            # bool adalah subclass int di Python, jadi ditolak eksplisit
            if (isinstance(nilai, bool) or not isinstance(nilai, int)
                    or nilai <= 0):
                return (f'Field {field} harus berupa bilangan bulat '
                        'lebih dari 0')
    return None


def _cari_by_id(request):
    """Mencari matakuliah berdasarkan {id} pada URL (objek atau None)."""
    return (request.dbsession.query(Matakuliah)
            .filter_by(id=int(request.matchdict['id'])).first())


def _kode_sudah_dipakai(request, kode_mk, kecuali_id=None):
    """Cek apakah kode_mk sudah dipakai matakuliah lain."""
    query = request.dbsession.query(Matakuliah).filter_by(kode_mk=kode_mk)
    if kecuali_id is not None:
        query = query.filter(Matakuliah.id != kecuali_id)
    return query.first() is not None


# 1. READ ALL: GET /api/matakuliah
@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    """Menampilkan seluruh daftar mata kuliah."""
    daftar = (request.dbsession.query(Matakuliah)
              .order_by(Matakuliah.id.asc()).all())
    return {'matakuliah': [mk.to_dict() for mk in daftar]}


# 2. READ ONE: GET /api/matakuliah/{id}
@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """Menampilkan detail satu mata kuliah. 404 jika tidak ditemukan."""
    mk = _cari_by_id(request)
    if mk is None:
        return _not_found(request.matchdict['id'])
    return {'matakuliah': mk.to_dict()}


# 3. CREATE: POST /api/matakuliah
@view_config(route_name='matakuliah_add', renderer='json')
def matakuliah_add(request):
    """Menambah mata kuliah baru. 400 jika data tidak lengkap/tidak valid."""
    data = _ambil_payload(request)
    if data is None:
        return _bad_request(
            'Body request harus berupa objek JSON yang valid')

    pesan = _validasi(data, wajib_lengkap=True)
    if pesan:
        return _bad_request(pesan)

    kode_mk = data['kode_mk'].strip()
    if _kode_sudah_dipakai(request, kode_mk):
        return _bad_request(f'Kode MK {kode_mk} sudah terdaftar')

    mk = Matakuliah(
        kode_mk=kode_mk,
        nama_mk=data['nama_mk'].strip(),
        sks=data['sks'],
        semester=data['semester'],
    )
    request.dbsession.add(mk)
    # flush agar id dari autoincrement PostgreSQL langsung terisi
    request.dbsession.flush()
    return {'success': True, 'matakuliah': mk.to_dict()}


# 4. UPDATE: PUT /api/matakuliah/{id}
@view_config(route_name='matakuliah_update', renderer='json')
def matakuliah_update(request):
    """Memperbarui data mata kuliah yang ada. 404 jika tidak ditemukan."""
    mk = _cari_by_id(request)
    if mk is None:
        return _not_found(request.matchdict['id'])

    data = _ambil_payload(request)
    if not data:
        return _bad_request(
            'Body request harus berupa objek JSON yang tidak kosong')

    pesan = _validasi(data, wajib_lengkap=False)
    if pesan:
        return _bad_request(pesan)

    if 'kode_mk' in data:
        kode_mk = data['kode_mk'].strip()
        if _kode_sudah_dipakai(request, kode_mk, kecuali_id=mk.id):
            return _bad_request(f'Kode MK {kode_mk} sudah terdaftar')
        mk.kode_mk = kode_mk
    if 'nama_mk' in data:
        mk.nama_mk = data['nama_mk'].strip()
    if 'sks' in data:
        mk.sks = data['sks']
    if 'semester' in data:
        mk.semester = data['semester']

    return {'success': True, 'matakuliah': mk.to_dict()}


# 5. DELETE: DELETE /api/matakuliah/{id}
@view_config(route_name='matakuliah_delete', renderer='json')
def matakuliah_delete(request):
    """Menghapus mata kuliah berdasarkan ID. 404 jika tidak ditemukan."""
    mk = _cari_by_id(request)
    if mk is None:
        return _not_found(request.matchdict['id'])

    request.dbsession.delete(mk)
    return {
        'success': True,
        'message': (f"Matakuliah dengan ID {request.matchdict['id']} "
                    "berhasil dihapus"),
    }
