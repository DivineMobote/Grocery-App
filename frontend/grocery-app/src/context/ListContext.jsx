import React, { createContext, useState } from 'react'; 

export const ListContext = createContext(null);

export const ListContextProvider = (props) => {
    const [listItems, setListItems] = useState({items : []});

    const addToList = (itemId) => {
        setListItems((prev) => {
            var newItems = prev.items;
            newItems.push(itemId);
            return {items: newItems};
        });
    }

    const contextValue = {listItems, addToList};
    console.log(listItems);

    return<ListContext.Provider value={contextValue}>{props.children}</ListContext.Provider>
};
