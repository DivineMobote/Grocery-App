import { useState, useContext } from 'react'
import { useNavigate } from 'react-router';
import React from 'react'; 
import ListItem from '../components/ListItem'
import {ListContext} from '../context/ListContext'
import '../styles/App.css'
import axios from 'axios';
import {ITEMS} from '../items';

const ViewList = () => {
  const { listItems } = useContext(ListContext);
  const items = listItems.items;
  const navigate = useNavigate();

  const calculateButtonClickHandler = async () => {
    const itemNames = [];
    for(let i = 0; i < items.length; i++) {
      let itemName = ITEMS[items[i]].itemName;
      itemNames.push(itemName);
    }
    console.log("Sending items:", itemNames);

    try {
      const response = await axios.post(`${import.meta.env.VITE_API_URL}sort-lists/`, {items: itemNames});
      const cheapestStore = response.data[0];
      navigate('/total', { state: { cheapestStore} });
      console.log("Store:" , cheapestStore);
      console.log("Response: ", response.data);
    }
    catch (error) {
      console.error('Error fetching prices: ', error);
    }
  }

  return (
    <div className="list-item-container">
      <h2>Your list:</h2>
      {items.map((item) => (<ListItem key={item} data={item}/>))}
      <button className="calculate-button" onClick={calculateButtonClickHandler}>Calculate!</button>
    </div>
  );
}

export default ViewList
