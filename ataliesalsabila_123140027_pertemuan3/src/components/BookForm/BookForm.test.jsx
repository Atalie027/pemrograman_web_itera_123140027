import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, it, expect, vi } from 'vitest'
import BookForm from './BookForm'

describe('BookForm', () => {
  it('menampilkan pesan error dan tidak submit jika kolom kosong', async () => {
    const onSubmit = vi.fn()
    render(<BookForm onSubmit={onSubmit} />)

    await userEvent.click(screen.getByRole('button', { name: /tambah buku/i }))

    expect(screen.getByText('Judul buku wajib diisi')).toBeInTheDocument()
    expect(screen.getByText('Nama penulis wajib diisi')).toBeInTheDocument()
    // Feedback visual: input diberi class error
    expect(screen.getByLabelText('Judul Buku')).toHaveClass('input-error')
    expect(onSubmit).not.toHaveBeenCalled()
  })

  it('memanggil onSubmit dengan data yang sudah di-trim saat valid', async () => {
    const onSubmit = vi.fn()
    render(<BookForm onSubmit={onSubmit} />)

    await userEvent.type(screen.getByLabelText('Judul Buku'), '  Atomic Habits  ')
    await userEvent.type(screen.getByLabelText('Penulis'), 'James Clear')
    await userEvent.selectOptions(screen.getByLabelText('Status'), 'baca')
    await userEvent.click(screen.getByRole('button', { name: /tambah buku/i }))

    expect(onSubmit).toHaveBeenCalledWith({
      title: 'Atomic Habits',
      author: 'James Clear',
      status: 'baca',
    })
  })

  it('mengisi form dengan data buku saat mode edit', () => {
    const book = { id: '1', title: 'Laskar Pelangi', author: 'Andrea Hirata', status: 'milik' }
    render(<BookForm onSubmit={() => {}} initialData={book} />)

    expect(screen.getByLabelText('Judul Buku')).toHaveValue('Laskar Pelangi')
    expect(screen.getByLabelText('Penulis')).toHaveValue('Andrea Hirata')
    expect(screen.getByRole('button', { name: /simpan perubahan/i })).toBeInTheDocument()
  })
})
