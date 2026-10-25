import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { BookProvider } from './context/BookContext'
import Navbar from './components/Navbar/Navbar'
import Home from './pages/Home/Home'
import Stats from './pages/Stats/Stats'
import NotFound from './pages/NotFound/NotFound'
import './App.css'

/**
 * Komponen root:
 * - BookProvider  -> menyediakan state global (Context API) ke seluruh aplikasi
 * - BrowserRouter -> mengaktifkan routing multi-halaman
 */
function App() {
  return (
    <BookProvider>
      <BrowserRouter>
        <div className="App">
          <Navbar />
          <main className="App-main">
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/stats" element={<Stats />} />
              <Route path="*" element={<NotFound />} />
            </Routes>
          </main>
          <footer className="App-footer">
            Aplikasi Manajemen Buku · Praktikum PAW · Teknik Informatika ITERA
          </footer>
        </div>
      </BrowserRouter>
    </BookProvider>
  )
}

export default App
