import { createContext, useContext, useState, useMemo } from 'react'
import PropTypes from 'prop-types'
import useLocalStorage from '../hooks/useLocalStorage'

const BookContext = createContext(null)

/**
 * Provider: menyimpan state global buku (CRUD), filter status, dan kata kunci pencarian.
 * Data buku disimpan permanen di localStorage lewat custom hook useLocalStorage.
 */
export function BookProvider({ children }) {
  const [books, setBooks] = useLocalStorage('books', [])
  const [filterStatus, setFilterStatus] = useState('semua')
  const [searchQuery, setSearchQuery] = useState('')
  const [editingBook, setEditingBook] = useState(null)

  // CREATE
  const addBook = (book) => {
    setBooks((prev) => [{ ...book, id: Date.now().toString() }, ...prev])
  }

  // UPDATE
  const updateBook = (id, changes) => {
    setBooks((prev) => prev.map((b) => (b.id === id ? { ...b, ...changes } : b)))
  }

  // DELETE
  const deleteBook = (id) => {
    setBooks((prev) => prev.filter((b) => b.id !== id))
    // Jika buku yang sedang diedit dihapus, batalkan mode edit
    setEditingBook((current) => (current && current.id === id ? null : current))
  }

  // Daftar buku setelah difilter status + pencarian judul/penulis
  const filteredBooks = useMemo(() => {
    const q = searchQuery.trim().toLowerCase()
    return books.filter((b) => {
      const matchStatus = filterStatus === 'semua' || b.status === filterStatus
      const matchSearch =
        q === '' ||
        b.title.toLowerCase().includes(q) ||
        b.author.toLowerCase().includes(q)
      return matchStatus && matchSearch
    })
  }, [books, filterStatus, searchQuery])

  const value = {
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
  }

  return <BookContext.Provider value={value}>{children}</BookContext.Provider>
}

BookProvider.propTypes = {
  children: PropTypes.node.isRequired,
}

// Hook kecil agar komponen cukup memanggil useBooks()
export function useBooks() {
  const context = useContext(BookContext)
  if (!context) {
    throw new Error('useBooks harus dipakai di dalam <BookProvider>')
  }
  return context
}
