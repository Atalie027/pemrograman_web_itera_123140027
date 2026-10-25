import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, it, expect, vi } from 'vitest'
import BookList from './BookList'

const books = [
  { id: '1', title: 'Bumi', author: 'Tere Liye', status: 'milik' },
  { id: '2', title: 'Bulan', author: 'Tere Liye', status: 'beli' },
]

describe('BookList', () => {
  it('menampilkan pesan kosong jika belum ada buku', () => {
    render(<BookList books={[]} onEdit={() => {}} onDelete={() => {}} />)
    expect(screen.getByText(/belum ada buku/i)).toBeInTheDocument()
  })

  it('menampilkan pesan berbeda saat hasil filter kosong', () => {
    render(<BookList books={[]} onEdit={() => {}} onDelete={() => {}} isFiltering />)
    expect(screen.getByText(/tidak ada buku yang cocok/i)).toBeInTheDocument()
  })

  it('merender semua buku beserta label statusnya', () => {
    render(<BookList books={books} onEdit={() => {}} onDelete={() => {}} />)
    expect(screen.getAllByRole('listitem')).toHaveLength(2)
    expect(screen.getByText('Bumi')).toBeInTheDocument()
    expect(screen.getByText('Dimiliki')).toBeInTheDocument()
    expect(screen.getByText('Ingin Dibeli')).toBeInTheDocument()
  })

  it('memanggil onEdit dan onDelete saat tombol diklik', async () => {
    const onEdit = vi.fn()
    const onDelete = vi.fn()
    render(<BookList books={books} onEdit={onEdit} onDelete={onDelete} />)

    await userEvent.click(screen.getByRole('button', { name: 'Edit Bumi' }))
    await userEvent.click(screen.getByRole('button', { name: 'Hapus Bulan' }))

    expect(onEdit).toHaveBeenCalledWith(books[0])
    expect(onDelete).toHaveBeenCalledWith('2')
  })
})
