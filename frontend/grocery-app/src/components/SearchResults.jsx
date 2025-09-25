import React from 'react';
import SearchItem from './SearchItem';
import { ITEMS } from '../items';

const SearchResults = ({ query }) => {
  // Only show items that START with the typed query (case insensitive)
  const filtered = ITEMS.filter(item =>
    item.itemName.toLowerCase().startsWith(query.toLowerCase())
  );

  return (
    <div className="search-item-container">
      {filtered.map(item => (
        <SearchItem key={item.id} data={item} />
      ))}
    </div>
  );
};

export default SearchResults;
