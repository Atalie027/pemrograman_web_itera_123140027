import PropTypes from 'prop-types'
import { STATUS_OPTIONS } from '../../constants/statusOptions'

/**
 * Komponen reusable #2: satu kartu buku dengan badge status dan tombol aksi.
 */
export default function BookItem({ book, onEdit, onDelete }) {
  const statusLabel = STATUS_OPTIONS.find((s) => s.value === book.status)?.label ?? book.status

  return (
    <li className="book-item">
      <div className="book-item__cover" aria-hidden="true">
        {book.title.charAt(0).toUpperCase()}
      </div>
      <div className="book-item__info">
        <h3 className="book-item__title">{book.title}</h3>
        <p className="book-item__author">oleh {book.author}</p>
        <span className={`badge badge--${book.status}`}>{statusLabel}</span>
      </div>
      <div className="book-item__actions">
        <button
          type="button"
          className="btn btn-small btn-ghost"
          onClick={() => onEdit(book)}
          aria-label={`Edit ${book.title}`}
        >
          Edit
        </button>
        <button
          type="button"
          className="btn btn-small btn-danger"
          onClick={() => onDelete(book.id)}
          aria-label={`Hapus ${book.title}`}
        >
          Hapus
        </button>
      </div>
    </li>
  )
}

BookItem.propTypes = {
  book: PropTypes.shape({
    id: PropTypes.string.isRequired,
    title: PropTypes.string.isRequired,
    author: PropTypes.string.isRequired,
    status: PropTypes.string.isRequired,
  }).isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
}
