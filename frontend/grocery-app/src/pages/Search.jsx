import { useState } from 'react'
import React from 'react'; 
import SearchItem from '../components/SearchItem'
import {ITEMS} from '../items'

const Search = () => {
    //TODO: Replace the search items in search-item-container with a component
    // that takes the input from that search bar and displays matches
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
