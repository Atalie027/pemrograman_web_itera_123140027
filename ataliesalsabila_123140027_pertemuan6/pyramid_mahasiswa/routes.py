def includeme(config):
    """Mendaftarkan static view dan seluruh route aplikasi."""
    config.add_static_view('static', 'static', cache_max_age=3600)
    config.add_route('home', '/')

    # ---- Route modul Mahasiswa ----
    # Predikat request_method membedakan GET (list) dan POST (add)
    # pada path yang sama. {id:\d{1,9}}: ID harus angka, selain itu 404.
    config.add_route('mahasiswa_list', '/api/mahasiswa',
                     request_method='GET')
    config.add_route('mahasiswa_add', '/api/mahasiswa',
                     request_method='POST')
    config.add_route('mahasiswa_detail', r'/api/mahasiswa/{id:\d{1,9}}',
                     request_method='GET')
    config.add_route('mahasiswa_update', r'/api/mahasiswa/{id:\d{1,9}}',
                     request_method='PUT')
    config.add_route('mahasiswa_delete', r'/api/mahasiswa/{id:\d{1,9}}',
                     request_method='DELETE')

    # ---- Route modul Matakuliah (tugas) ----
    config.add_route('matakuliah_list', '/api/matakuliah',
                     request_method='GET')
    config.add_route('matakuliah_add', '/api/matakuliah',
                     request_method='POST')
    config.add_route('matakuliah_detail', r'/api/matakuliah/{id:\d{1,9}}',
                     request_method='GET')
    config.add_route('matakuliah_update', r'/api/matakuliah/{id:\d{1,9}}',
                     request_method='PUT')
    config.add_route('matakuliah_delete', r'/api/matakuliah/{id:\d{1,9}}',
                     request_method='DELETE')
