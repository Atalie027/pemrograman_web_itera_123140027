import { useState } from 'react'
import PropTypes from 'prop-types'
import { STATUS_OPTIONS } from '../../constants/statusOptions'
import './BookForm.css'

const EMPTY_FORM = { title: '', author: '', status: 'milik' }

/**
 * Komponen reusable #1: form tambah / edit buku.
 * - Mode tambah : initialData = null
 * - Mode edit   : initialData berisi buku yang sedang diedit
 * Validasi: judul dan penulis wajib diisi, dengan feedback visual (border merah + pesan).
 *
 * Catatan: state awal diambil dari initialData. Untuk berganti buku yang diedit,
 * parent memberi prop `key` berbeda sehingga form otomatis di-reset (pola yang direkomendasikan React).
 */
export default function BookForm({ onSubmit, initialData = null, onCancel = () => {} }) {
  const [form, setForm] = useState(
    initialData
      ? { title: initialData.title, author: initialData.author, status: initialData.status }
      : EMPTY_FORM,
  )
  const [errors, setErrors] = useState({})

  const isEditing = Boolean(initialData)

  const handleChange = (e) => {
    const { name, value } = e.target
    setForm((prev) => ({ ...prev, [name]: value }))
    // Hapus pesan error begitu pengguna mulai mengetik lagi
    if (errors[name]) {
      setErrors((prev) => ({ ...prev, [name]: '' }))
    }
  }

  // Validasi kolom wajib isi (spasi saja dianggap kosong)
  const validate = () => {
    const newErrors = {}
    if (!form.title.trim()) newErrors.title = 'Judul buku wajib diisi'
    if (!form.author.trim()) newErrors.author = 'Nama penulis wajib diisi'
    return newErrors
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    const newErrors = validate()
    setErrors(newErrors)
    if (Object.keys(newErrors).length > 0) return

    onSubmit({
      title: form.title.trim(),
      author: form.author.trim(),
      status: form.status,
    })
    if (!isEditing) setForm(EMPTY_FORM)
  }

  return (
    <form className="book-form" onSubmit={handleSubmit} noValidate>
      <h2 className="book-form__title">{isEditing ? 'Edit Buku' : 'Tambah Buku Baru'}</h2>

      <div className="form-group">
        <label htmlFor="title">Judul Buku</label>
        <input
          id="title"
          name="title"
          type="text"
          placeholder="Contoh: Atomic Habits"
          value={form.title}
          onChange={handleChange}
          className={errors.title ? 'input-error' : ''}
          aria-invalid={Boolean(errors.title)}
        />
        {errors.title && (
          <span className="error-text" role="alert">
            {errors.title}
          </span>
        )}
      </div>

      <div className="form-group">
        <label htmlFor="author">Penulis</label>
        <input
          id="author"
          name="author"
          type="text"
          placeholder="Contoh: James Clear"
          value={form.author}
          onChange={handleChange}
          className={errors.author ? 'input-error' : ''}
          aria-invalid={Boolean(errors.author)}
        />
        {errors.author && (
          <span className="error-text" role="alert">
            {errors.author}
          </span>
        )}
      </div>

      <div className="form-group">
        <label htmlFor="status">Status</label>
        <select id="status" name="status" value={form.status} onChange={handleChange}>
          {STATUS_OPTIONS.map((opt) => (
            <option key={opt.value} value={opt.value}>
              {opt.label}
            </option>
          ))}
        </select>
      </div>

      <div className="form-actions">
        <button type="submit" className="btn btn-primary">
          {isEditing ? 'Simpan Perubahan' : 'Tambah Buku'}
        </button>
        {isEditing && (
          <button type="button" className="btn btn-ghost" onClick={onCancel}>
            Batal
          </button>
        )}
      </div>
    </form>
  )
}

BookForm.propTypes = {
  onSubmit: PropTypes.func.isRequired,
  initialData: PropTypes.shape({
    id: PropTypes.string,
    title: PropTypes.string,
    author: PropTypes.string,
    status: PropTypes.string,
  }),
  onCancel: PropTypes.func,
}
