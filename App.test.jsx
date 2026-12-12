import { render, screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import App from '../App'

async function tambah(title, author, status) {
  await userEvent.type(screen.getByLabelText('Judul'), title)
  await userEvent.type(screen.getByLabelText('Penulis'), author)
  await userEvent.selectOptions(screen.getByLabelText('Status'), status)
  await userEvent.click(screen.getByRole('button', { name: /tambah buku/i }))
}

describe('App (integrasi)', () => {
  it('menambah buku dan menyimpannya ke localStorage', async () => {
    render(<App />)
    await tambah('Bumi', 'Tere Liye', 'milik')
    expect(screen.getByRole('heading', { name: 'Bumi' })).toBeInTheDocument()
    expect(JSON.parse(localStorage.getItem('books'))).toHaveLength(1)
  })

  it('mencari berdasarkan judul atau penulis', async () => {
    render(<App />)
    await tambah('Bumi', 'Tere Liye', 'milik')
    await tambah('Dilan', 'Pidi Baiq', 'beli')
    await userEvent.type(screen.getByLabelText('Cari buku'), 'pidi')
    expect(screen.queryByRole('heading', { name: 'Bumi' })).not.toBeInTheDocument()
    expect(screen.getByRole('heading', { name: 'Dilan' })).toBeInTheDocument()
  })

  it('memfilter berdasarkan status', async () => {
    render(<App />)
    await tambah('Bumi', 'Tere Liye', 'milik')
    await tambah('Dilan', 'Pidi Baiq', 'beli')
    const group = screen.getByRole('group', { name: /filter status/i })
    await userEvent.click(within(group).getByRole('button', { name: 'Ingin Dibeli' }))
    expect(screen.queryByRole('heading', { name: 'Bumi' })).not.toBeInTheDocument()
    expect(screen.getByRole('heading', { name: 'Dilan' })).toBeInTheDocument()
  })

  it('mengedit buku', async () => {
    render(<App />)
    await tambah('Bumi', 'Tere Liye', 'milik')
    await userEvent.click(screen.getByLabelText('Edit Bumi'))
    const judul = screen.getByLabelText('Judul')
    await userEvent.clear(judul)
    await userEvent.type(judul, 'Bulan')
    await userEvent.click(screen.getByRole('button', { name: /simpan perubahan/i }))
    expect(screen.getByRole('heading', { name: 'Bulan' })).toBeInTheDocument()
  })

  it('menghapus buku', async () => {
    vi.spyOn(window, 'confirm').mockReturnValue(true)
    render(<App />)
    await tambah('Bumi', 'Tere Liye', 'milik')
    await userEvent.click(screen.getByLabelText('Hapus Bumi'))
    expect(screen.queryByRole('heading', { name: 'Bumi' })).not.toBeInTheDocument()
  })
})
