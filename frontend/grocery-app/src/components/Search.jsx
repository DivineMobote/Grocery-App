import { useState } from 'react'
import React from 'react'; 

function SearchItem(){
    return(
        <div className='search-item'>
            <p>hi, im a search item! <button>+</button></p>
        </div>
    );
}

const Search = () => {
  return (
    <div>
        <input type='text' placeholder='Search...'></input>
        <SearchItem/>
        <SearchItem/>
        <SearchItem/>
    </div>
);
}

export default Search
