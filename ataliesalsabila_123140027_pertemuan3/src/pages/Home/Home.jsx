import { useBooks } from '../../context/BookContext'
import BookForm from '../../components/BookForm/BookForm'
import BookList from '../../components/BookList/BookList'
import BookFilter from '../../components/BookFilter/BookFilter'
import './Home.css'

/**
 * Halaman utama: form tambah/edit di kiri, pencarian + filter + daftar buku di kanan.
 * Semua data dan aksi diambil dari BookContext (tidak ada prop drilling).
 */
export default function Home() {
  const {
    books,
    filteredBooks,
    filterStatus,
    setFilterStatus,
    searchQuery,
    setSearchQuery,
    editingBook,
    setEditingBook,
    addBook,
    updateBook,
    deleteBook,
  } = useBooks()

  // Satu handler untuk dua mode: kalau sedang edit -> update, kalau tidak -> tambah
  const handleSubmit = (data) => {
    if (editingBook) {
      updateBook(editingBook.id, data)
      setEditingBook(null)
    } else {
      addBook(data)
    }
  }

  const handleEdit = (book) => {
    setEditingBook(book)
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  const handleDelete = (id) => {
    if (window.confirm('Yakin ingin menghapus buku ini?')) {
      deleteBook(id)
    }
  }

  const isFiltering = filterStatus !== 'semua' || searchQuery.trim() !== ''

  return (
    <div className="home">
      <section className="home__hero">
        <h1>Koleksi Bukumu</h1>
        <p>Catat buku yang kamu miliki, sedang dibaca, atau ingin dibeli.</p>
      </section>

      <div className="home__layout">
        <aside className="home__form">
          {/* key berubah saat pindah buku/mode -> form di-reset dengan data yang sesuai */}
          <BookForm
            key={editingBook ? editingBook.id : 'new'}
            onSubmit={handleSubmit}
            initialData={editingBook}
            onCancel={() => setEditingBook(null)}
          />
        </aside>

        <section className="home__content">
          <BookFilter
            searchQuery={searchQuery}
            onSearchChange={setSearchQuery}
            filterStatus={filterStatus}
            onFilterChange={setFilterStatus}
          />
          <p className="home__count">
            Menampilkan {filteredBooks.length} dari {books.length} buku
          </p>
          <BookList
            books={filteredBooks}
            onEdit={handleEdit}
            onDelete={handleDelete}
            isFiltering={isFiltering}
          />
        </section>
      </div>
    </div>
  )
}
