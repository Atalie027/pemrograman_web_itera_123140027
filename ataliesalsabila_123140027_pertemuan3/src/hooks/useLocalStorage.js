import { useState, useEffect } from 'react'

/**
 * Custom hook #1: useLocalStorage
 * Bekerja seperti useState, tetapi nilainya otomatis disimpan ke localStorage
 * sehingga data tetap ada setelah halaman di-refresh.
 *
 * @param {string} key - nama kunci di localStorage
 * @param {*} initialValue - nilai awal jika belum ada data tersimpan
 */
export default function useLocalStorage(key, initialValue) {
  // Lazy initializer: localStorage hanya dibaca sekali saat render pertama
  const [value, setValue] = useState(() => {
    try {
      const saved = localStorage.getItem(key)
      return saved !== null ? JSON.parse(saved) : initialValue
    } catch (error) {
      // Data rusak / localStorage tidak tersedia -> pakai nilai awal
      console.error(`Gagal membaca localStorage["${key}"]:`, error)
      return initialValue
    }
  })

  // Setiap value berubah, simpan ulang ke localStorage
  useEffect(() => {
    try {
      localStorage.setItem(key, JSON.stringify(value))
    } catch (error) {
      console.error(`Gagal menyimpan localStorage["${key}"]:`, error)
    }
  }, [key, value])

  return [value, setValue]
}
