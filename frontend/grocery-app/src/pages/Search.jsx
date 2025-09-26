import React, { useState, useContext } from 'react';
import SearchResults from '../components/SearchResults';
import { ListContext } from '../context/ListContext';

const Search = () => {
  const [query, setQuery] = useState("");
  // Pull feedback + clearer from context
  const { feedback, setFeedback } = useContext(ListContext);

  return (
    <div>
      {/* Feedback banner  */}
      {feedback && (
        <div className="feedback">
          <span>{feedback}</span>
          <button
            className="feedback-close"
            onClick={() => setFeedback("")}
            aria-label="Dismiss message"
          >
            ×
          </button>
        </div>
      )}

      <input
        type="text"
        placeholder="Search..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />

      <SearchResults query={query} />
    </div>
  );
};

export default Search;
