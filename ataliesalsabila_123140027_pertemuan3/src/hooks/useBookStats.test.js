import { renderHook } from '@testing-library/react'
import { describe, it, expect } from 'vitest'
import useBookStats from './useBookStats'

const sampleBooks = [
  { id: '1', title: 'A', author: 'X', status: 'milik' },
  { id: '2', title: 'B', author: 'Y', status: 'milik' },
  { id: '3', title: 'C', author: 'Z', status: 'baca' },
  { id: '4', title: 'D', author: 'W', status: 'beli' },
]

describe('useBookStats', () => {
  it('menghitung total dan jumlah per status dengan benar', () => {
    const { result } = renderHook(() => useBookStats(sampleBooks))
    expect(result.current.total).toBe(4)
    expect(result.current.owned).toBe(2)
    expect(result.current.reading).toBe(1)
    expect(result.current.wishlist).toBe(1)
    expect(result.current.ownedPercent).toBe(50)
  })

  it('mengembalikan 0 (bukan NaN) saat tidak ada buku', () => {
    const { result } = renderHook(() => useBookStats([]))
    expect(result.current.total).toBe(0)
    expect(result.current.ownedPercent).toBe(0)
    expect(result.current.wishlistPercent).toBe(0)
  })
})
