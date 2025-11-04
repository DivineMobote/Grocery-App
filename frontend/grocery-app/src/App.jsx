import { useState } from 'react'
import './styles/App.css'
import { Routes, Route } from 'react-router-dom'
import Search from './pages/Search'
import ViewList from './pages/ViewList'
import ViewTotal from './pages/ViewTotal'
import Stores from './pages/Stores'
import Navbar from './components/Navbar'
import {ListContextProvider} from './context/ListContext'

function App() {
  return (
    <div>
      <ListContextProvider>
        <Navbar />
        <Routes>
          <Route path="/" element={<Search/>}></Route>
          <Route path="/list" element={<ViewList/>}></Route>
          <Route path="/total" element={<ViewTotal/>}></Route>
          <Route path="/stores" element={<Stores/>} />
        </Routes>
      </ListContextProvider>
    </div>
)
}

export default App
