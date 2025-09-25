import { useState } from 'react';
import React from 'react'; 
import SearchResults from '../components/SearchResults';

const Search = () => {
  const [query, setQuery] = useState("");

  return (
    <div>
      <input 
        type="text" 
        placeholder="Search..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />
      
      {/* Pass the query down to SearchResults */}
      <SearchResults query={query} />
    </div>
  );
}

export default Search;

