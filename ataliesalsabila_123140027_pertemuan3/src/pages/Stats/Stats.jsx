import { Link } from 'react-router-dom'
import { useBooks } from '../../context/BookContext'
import useBookStats from '../../hooks/useBookStats'
import './Stats.css'

/**
 * Halaman statistik: ringkasan jumlah buku per status memakai custom hook useBookStats.
 */
export default function Stats() {
  const { books } = useBooks()
  const stats = useBookStats(books)

  const cards = [
    { key: 'owned', label: 'Dimiliki', count: stats.owned, percent: stats.ownedPercent },
    { key: 'reading', label: 'Sedang Dibaca', count: stats.reading, percent: stats.readingPercent },
    { key: 'wishlist', label: 'Ingin Dibeli', count: stats.wishlist, percent: stats.wishlistPercent },
  ]

  return (
    <div className="stats">
      <section className="stats__hero">
        <h1>Statistik Koleksi</h1>
        <p>Gambaran singkat isi rak bukumu.</p>
      </section>

      <div className="stats__total">
        <span className="stats__total-number" data-testid="total-books">
          {stats.total}
        </span>
        <span className="stats__total-label">Total Buku</span>
      </div>

      <div className="stats__grid">
        {cards.map((card) => (
          <div key={card.key} className={`stat-card stat-card--${card.key}`}>
            <span className="stat-card__count">{card.count}</span>
            <span className="stat-card__label">{card.label}</span>
            <div className="stat-card__bar" aria-hidden="true">
              <div className="stat-card__bar-fill" style={{ width: `${card.percent}%` }} />
            </div>
            <span className="stat-card__percent">{card.percent}% dari koleksi</span>
          </div>
        ))}
      </div>

      {stats.total === 0 && (
        <p className="stats__empty">
          Belum ada data. <Link to="/">Tambah buku dulu</Link> untuk melihat statistik.
        </p>
      )}
    </div>
  )
}
