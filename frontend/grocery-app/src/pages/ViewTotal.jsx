import { useState, useContext } from 'react'
import { useLocation } from 'react-router';
import React from 'react'; 
import ListItem from '../components/ListItem'
import {ListContext} from '../context/ListContext'
import axios from 'axios';
import {ITEMS} from '../items';
import '../styles/App.css';

const ViewTotal = () => {
    const { listItems } = useContext(ListContext);
    const items = listItems.items;

    // Used in conjuction with navigate in ViewList.jsx
    const location = useLocation();

    // Use location to access the cheapestStore object sent from navigate. Assign this object to store constant.
    const store = location.state?.cheapestStore || null;

    // Display the user's best deal including the store name, address and total price of the user's grocery list
    return (
        <div id="total-page">
            <div id="total-box">
                <h1>Your best deal:</h1>
                <p>Store: {store.store}</p>
                <p>Address: {store.address}</p>
                <p>Total: {store.total_price}</p>
            </div>
        </div>
    )
}

export default ViewTotal;