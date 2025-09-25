import { useState } from 'react'
import React from 'react'; 

function ListItem(){
    return(
        <div className='list-item'>
            <p>hi, im a list item!</p>
        </div>
    );
}

const ViewList = () => {
  return (
    <div>
      <p>Your list:</p>
      <ListItem />
      <ListItem />
      <ListItem />
      <button>Calculate!</button>
    </div>
);
}

export default ViewList
