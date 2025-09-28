import { useState } from 'react'
import React from 'react'; 
import {Link} from 'react-router-dom'
import '../styles/App.css'
import listIcon from '../assets/listview.png'
import searchIcon from '../assets/search.png'

const Navbar = () => {
  return (
    <div className='navbar'>
      <ul>
        <div className='navbar-link'><Link to="/"><li><img src={searchIcon}></img>Search</li></Link></div>
        <div className='navbar-link'><Link to="/list"><li><img src={listIcon}></img>View List</li></Link></div>
      </ul>
    </div>
  
  );
}

export default Navbar
