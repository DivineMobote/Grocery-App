import { useState } from 'react'
import './App.css'
import Search from './components/Search'
import { Routes, Route } from 'react-router-dom'
import ViewList from './components/ViewList'
import Navbar from './components/Navbar'

function App() {
  return (
    <div> 
      <Navbar />
      <Routes>
        <Route path="/" element={<Search/>}></Route>
        <Route path="/list" element={<ViewList/>}></Route>
      </Routes>
    </div>
)
}

export default App
