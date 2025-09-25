import { useState } from 'react'
import React from 'react'; 
import SearchItem from '../components/SearchItem'
import {ITEMS} from '../items'

const Search = () => {
  return (
    <div>
        <input type='text' placeholder='Search...'></input>
        
        <div className='search-item-container'>
            {ITEMS.map((item) => (<SearchItem key={item.id} data={item}/>))}
        </div>
    </div>
);
}

export default Search
