import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe, it, expect, vi } from 'vitest'
import BookFilter from './BookFilter'

describe('BookFilter', () => {
  it('memanggil onFilterChange saat tab status diklik', async () => {
    const onFilterChange = vi.fn()
    render(
      <BookFilter
        searchQuery=""
        onSearchChange={() => {}}
        filterStatus="semua"
        onFilterChange={onFilterChange}
      />,
    )

    await userEvent.click(screen.getByRole('button', { name: 'Sedang Dibaca' }))
    expect(onFilterChange).toHaveBeenCalledWith('baca')
  })

  it('menandai tab aktif dan memanggil onSearchChange saat mengetik', async () => {
    const onSearchChange = vi.fn()
    render(
      <BookFilter
        searchQuery=""
        onSearchChange={onSearchChange}
        filterStatus="beli"
        onFilterChange={() => {}}
      />,
    )

    expect(screen.getByRole('button', { name: 'Ingin Dibeli' })).toHaveAttribute('aria-pressed', 'true')

    await userEvent.type(screen.getByLabelText('Cari buku'), 'a')
    expect(onSearchChange).toHaveBeenCalledWith('a')
  })
})
