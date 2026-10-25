// Menambahkan matcher tambahan seperti toBeInTheDocument()
import '@testing-library/jest-dom/vitest'
import { afterEach } from 'vitest'
import { cleanup } from '@testing-library/react'

// Bersihkan DOM dan localStorage setelah setiap test agar antar test tidak saling memengaruhi
afterEach(() => {
  cleanup()
  localStorage.clear()
})
