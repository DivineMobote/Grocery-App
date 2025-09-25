import { useContext, useState } from 'react'
import React from 'react'; 
import {ITEMS} from '../items'

const ListItem = (props) => {
    const id = props.data;
    var item = ITEMS[id-1];
    return(
        <div className='list-item'>
            <p>{item.itemName}</p>
        </div>
    )
}

export default ListItem
