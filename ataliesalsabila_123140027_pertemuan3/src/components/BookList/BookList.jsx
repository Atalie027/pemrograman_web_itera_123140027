import PropTypes from 'prop-types'
import BookItem from './BookItem'
import './BookList.css'

/**
 * Komponen reusable #3: daftar buku.
 * Menampilkan pesan kosong yang berbeda untuk "belum ada buku" vs "hasil filter/pencarian kosong".
 */
export default function BookList({ books, onEdit, onDelete, isFiltering = false }) {
  if (books.length === 0) {
    return (
      <div className="book-list__empty">
        <div className="book-list__empty-icon" aria-hidden="true">📚</div>
        <p>
          {isFiltering
            ? 'Tidak ada buku yang cocok dengan filter atau pencarian.'
            : 'Belum ada buku. Tambahkan buku pertamamu!'}
        </p>
      </div>
    )
  }

  return (
    <ul className="book-list">
      {books.map((book) => (
        <BookItem key={book.id} book={book} onEdit={onEdit} onDelete={onDelete} />
      ))}
    </ul>
  )
}

BookList.propTypes = {
  books: PropTypes.arrayOf(
    PropTypes.shape({
      id: PropTypes.string.isRequired,
      title: PropTypes.string.isRequired,
      author: PropTypes.string.isRequired,
      status: PropTypes.string.isRequired,
    }),
  ).isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
  isFiltering: PropTypes.bool,
}
