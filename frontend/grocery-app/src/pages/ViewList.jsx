import { useState, useContext } from 'react'
import React from 'react'; 
import ListItem from '../components/ListItem'
import {ListContext} from '../context/ListContext'
import '../styles/App.css'


const ViewList = () => {
  const { listItems } = useContext(ListContext);
  var items = listItems.items;
  return (
    <div className="list-item-container">
      <h2>Your list:</h2>
      {items.map((item) => (<ListItem key={item} data={item}/>))}
      <button className="calculate-button">Calculate!</button>
    </div>
);
}

export default ViewList
