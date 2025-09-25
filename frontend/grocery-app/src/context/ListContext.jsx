import React, { createContext, useState } from 'react'; 

export const ListContext = createContext(null);

export const ListContextProvider = (props) => {
    const [listItems, setListItems] = useState({items : []});

    const addToList = (itemId) => {
        setListItems((prev) => {
            var newItems = prev.items;
            //if the value is not already found in the list, add it.
            if(!newItems.includes(itemId)){
                newItems.push(itemId);
            }
            return {items: newItems};
        });
    }

    const removeFromList = (itemId) => {
        setListItems((prev) => {
            var newItems = prev.items;
            //if the value is found in the list, remove it.
            if(newItems.includes(itemId)){
                newItems.splice(newItems.indexOf(itemId), 1);
            }
            return {items: newItems};
        });
    }

    const contextValue = {listItems, addToList, removeFromList};
    console.log(listItems);

    return<ListContext.Provider value={contextValue}>{props.children}</ListContext.Provider>
};
