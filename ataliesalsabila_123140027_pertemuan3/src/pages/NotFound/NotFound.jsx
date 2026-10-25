import { Link } from 'react-router-dom'
import './NotFound.css'

// Halaman 404 untuk rute yang tidak dikenal
export default function NotFound() {
  return (
    <div className="not-found">
      <h1>404</h1>
      <p>Halaman yang kamu cari tidak ditemukan.</p>
      <Link to="/" className="btn btn-primary">
        Kembali ke Beranda
      </Link>
    </div>
  )
}
