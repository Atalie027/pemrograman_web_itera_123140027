import { useMemo } from 'react'

/**
 * Custom hook #2: useBookStats
 * Menghitung statistik koleksi buku (total, jumlah per status, dan persentase).
 * useMemo dipakai agar perhitungan hanya diulang saat daftar buku berubah.
 *
 * @param {Array} books - daftar buku
 */
export default function useBookStats(books) {
  return useMemo(() => {
    const total = books.length
    const owned = books.filter((b) => b.status === 'milik').length
    const reading = books.filter((b) => b.status === 'baca').length
    const wishlist = books.filter((b) => b.status === 'beli').length

    const percent = (n) => (total === 0 ? 0 : Math.round((n / total) * 100))

    return {
      total,
      owned,
      reading,
      wishlist,
      ownedPercent: percent(owned),
      readingPercent: percent(reading),
      wishlistPercent: percent(wishlist),
    }
  }, [books])
}
