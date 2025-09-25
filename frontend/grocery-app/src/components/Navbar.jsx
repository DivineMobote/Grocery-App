import { useState } from 'react'
import React from 'react'; 
import {Link} from 'react-router-dom'

const Navbar = () => {
  return (
    <ul>
        <Link to="/"><li>Search</li></Link>
        <Link to="/list"><li>View List</li></Link>
    </ul>
  );
}

export default Navbar
