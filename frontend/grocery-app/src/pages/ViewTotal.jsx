import React from 'react';
import { useLocation } from 'react-router-dom';
import '../styles/App.css';

const ViewTotal = () => {
  const location = useLocation();
  const sortedStores = location.state?.sortedStores || [];

  // No store has all items
  if (!sortedStores || sortedStores.length === 0) {
    return (
      <div className="container mt-5 text-center">
        <div className="alert alert-info p-5">
          <h2>No single store has all your items right now</h2>
          <p className="lead">Try removing a few items from your list and calculate again!</p>
          <button 
            className="btn btn-primary btn-lg mt-3"
            onClick={() => window.history.back()}
          >
            Back to List
          </button>
        </div>
      </div>
    );
  }

  const cheapest = sortedStores[0];

  return (
    <div className="container mt-5">
      <h1 className="text-center mb-5 text-success">Best Deal Found!</h1>

      {/* Winner Card */}
      <div className="card mx-auto shadow-lg border-success" style={{ maxWidth: '600px' }}>
        <div className="card-header bg-success text-white text-center py-4">
          <h2 className="mb-0">{cheapest.store}</h2>
          <h5>Cheapest store with <strong>ALL</strong> your items</h5>
        </div>
        <div className="card-body text-center py-5">
          <h1 className="display-4 text-success">
            ${Number(cheapest.total_price).toFixed(2)}
          </h1>
          <p className="text-muted fs-5">{cheapest.address}</p>
        </div>
      </div>

      {/* Other stores */}
      {sortedStores.length > 1 && (
        <>
          <h4 className="mt-5 mb-4 text-center">Other stores that also have everything:</h4>
          <div className="row justify-content-center">
            {sortedStores.slice(1).map((store, index) => (
              <div key={index} className="col-md-4 mb-3">
                <div className="card h-100 text-center">
                  <div className="card-body">
                    <h5>{store.store}</h5>
                    <p className="text-muted small">{store.address}</p>
                    <h4 className="text-primary">
                      ${Number(store.total_price).toFixed(2)}
                    </h4>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </>
      )}

      <div className="text-center mt-5">
        <button 
          className="btn btn-outline-secondary btn-lg"
          onClick={() => window.history.back()}
        >
          Back to List
        </button>
      </div>
    </div>
  );
};

export default ViewTotal;