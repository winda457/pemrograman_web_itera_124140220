import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { BookProvider } from './context/BookContext'
import Navbar from './components/Navbar/Navbar'
import Home from './pages/Home/Home'
import Stats from './pages/Stats/Stats'
import './App.css'

/** Root: Context Provider membungkus Router dengan dua halaman. */
export default function App() {
  return (
    <BookProvider>
      <BrowserRouter>
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/stats" element={<Stats />} />
          <Route path="*" element={<Home />} />
        </Routes>
      </BrowserRouter>
    </BookProvider>
  )
}
