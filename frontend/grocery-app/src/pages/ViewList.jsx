import { useState, useContext } from 'react'
import React from 'react'; 
import ListItem from '../components/ListItem'
import {ListContext} from '../context/ListContext'


const ViewList = () => {
  const { listItems } = useContext(ListContext);
  var items = listItems.items;
  return (
    <div>
      <p>Your list:</p>
      {items.map((item) => (<ListItem key={item} data={item}/>))}
      <button>Calculate!</button>
    </div>
);
}

export default ViewList
