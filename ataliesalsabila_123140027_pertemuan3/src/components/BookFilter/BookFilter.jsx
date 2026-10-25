import PropTypes from 'prop-types'
import { STATUS_OPTIONS } from '../../constants/statusOptions'
import './BookFilter.css'

/**
 * Komponen reusable: kotak pencarian (judul/penulis) + tombol filter status.
 * Komponen ini "controlled": nilainya datang dari props, perubahan dikirim lewat callback.
 */
export default function BookFilter({ searchQuery, onSearchChange, filterStatus, onFilterChange }) {
  const options = [{ value: 'semua', label: 'Semua' }, ...STATUS_OPTIONS]

  return (
    <div className="book-filter">
      <input
        type="search"
        className="book-filter__search"
        placeholder="Cari judul atau penulis..."
        value={searchQuery}
        onChange={(e) => onSearchChange(e.target.value)}
        aria-label="Cari buku"
      />
      <div className="book-filter__tabs" role="group" aria-label="Filter status">
        {options.map((opt) => (
          <button
            key={opt.value}
            type="button"
            className={`filter-tab ${filterStatus === opt.value ? 'filter-tab--active' : ''}`}
            onClick={() => onFilterChange(opt.value)}
            aria-pressed={filterStatus === opt.value}
          >
            {opt.label}
          </button>
        ))}
      </div>
    </div>
  )
}

BookFilter.propTypes = {
  searchQuery: PropTypes.string.isRequired,
  onSearchChange: PropTypes.func.isRequired,
  filterStatus: PropTypes.string.isRequired,
  onFilterChange: PropTypes.func.isRequired,
}
