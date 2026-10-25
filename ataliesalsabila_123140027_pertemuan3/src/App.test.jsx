import { render, screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, it, expect, vi, beforeEach } from 'vitest'
import App from './App'

// Helper: isi form lalu klik tambah
async function addBook(title, author, status = 'milik') {
  await userEvent.type(screen.getByLabelText('Judul Buku'), title)
  await userEvent.type(screen.getByLabelText('Penulis'), author)
  await userEvent.selectOptions(screen.getByLabelText('Status'), status)
  await userEvent.click(screen.getByRole('button', { name: /tambah buku/i }))
}

describe('App (integrasi)', () => {
  beforeEach(() => {
    window.history.pushState({}, '', '/')
    window.scrollTo = vi.fn()
  })

  it('menambah buku, menampilkannya, dan menyimpannya ke localStorage', async () => {
    render(<App />)
    await addBook('Atomic Habits', 'James Clear')

    expect(screen.getByText('Atomic Habits')).toBeInTheDocument()
    const saved = JSON.parse(localStorage.getItem('books'))
    expect(saved).toHaveLength(1)
    expect(saved[0]).toMatchObject({ title: 'Atomic Habits', author: 'James Clear', status: 'milik' })
  })

  it('mencari buku berdasarkan judul atau penulis', async () => {
    render(<App />)
    await addBook('Bumi', 'Tere Liye')
    await addBook('Laskar Pelangi', 'Andrea Hirata')

    await userEvent.type(screen.getByLabelText('Cari buku'), 'andrea')
    const list = screen.getByRole('list')
    expect(within(list).getByText('Laskar Pelangi')).toBeInTheDocument()
    expect(within(list).queryByText('Bumi')).not.toBeInTheDocument()
  })

  it('memfilter buku berdasarkan status', async () => {
    render(<App />)
    await addBook('Bumi', 'Tere Liye', 'milik')
    await addBook('Bulan', 'Tere Liye', 'beli')

    await userEvent.click(screen.getByRole('button', { name: 'Ingin Dibeli' }))
    const list = screen.getByRole('list')
    expect(within(list).getByText('Bulan')).toBeInTheDocument()
    expect(within(list).queryByText('Bumi')).not.toBeInTheDocument()
  })

  it('mengedit buku yang sudah ada', async () => {
    render(<App />)
    await addBook('Judul Lama', 'Penulis A')

    await userEvent.click(screen.getByRole('button', { name: 'Edit Judul Lama' }))
    const titleInput = screen.getByLabelText('Judul Buku')
    await userEvent.clear(titleInput)
    await userEvent.type(titleInput, 'Judul Baru')
    await userEvent.click(screen.getByRole('button', { name: /simpan perubahan/i }))

    expect(screen.getByText('Judul Baru')).toBeInTheDocument()
    expect(screen.queryByText('Judul Lama')).not.toBeInTheDocument()
  })

  it('menghapus buku setelah konfirmasi', async () => {
    vi.spyOn(window, 'confirm').mockReturnValue(true)
    render(<App />)
    await addBook('Akan Dihapus', 'Penulis B')

    await userEvent.click(screen.getByRole('button', { name: 'Hapus Akan Dihapus' }))
    expect(screen.queryByText('Akan Dihapus')).not.toBeInTheDocument()
    expect(JSON.parse(localStorage.getItem('books'))).toHaveLength(0)
  })

  it('berpindah ke halaman statistik lewat navbar', async () => {
    render(<App />)
    await addBook('Bumi', 'Tere Liye')

    await userEvent.click(screen.getByRole('link', { name: 'Statistik' }))
    expect(screen.getByRole('heading', { name: 'Statistik Koleksi' })).toBeInTheDocument()
    expect(screen.getByTestId('total-books')).toHaveTextContent('1')
  })
})
