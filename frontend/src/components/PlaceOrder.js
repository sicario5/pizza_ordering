import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';

function PlaceOrder() {
  const [pizzaSize, setPizzaSize] = useState('SMALL');
  const [quantity, setQuantity] = useState(1);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);
  const { tokens } = useAuth();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8000/orders/orders', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${tokens.access}`
        },
        body: JSON.stringify({
          pizza_size: pizzaSize,
          quantity: quantity
        })
      });

      if (response.ok) {
        setSuccess(true);
        setTimeout(() => setSuccess(false), 3000);
      } else {
        const errorData = await response.json();
        setError(errorData.detail || 'Failed to place order');
      }
    } catch (error) {
      setError('Network error. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="order-container">
      <h2>Place Your Order</h2>
      {success && <div className="success-message">Order placed successfully!</div>}
      {error && <div className="error-message">{error}</div>}
      <form onSubmit={handleSubmit} className="order-form">
        <div className="form-group">
          <label htmlFor="pizzaSize">Pizza Size</label>
          <select
            id="pizzaSize"
            value={pizzaSize}
            onChange={(e) => setPizzaSize(e.target.value)}
          >
            <option value="SMALL">Small</option>
            <option value="MEDIUM">Medium</option>
            <option value="LARGE">Large</option>
            <option value="EXTRA-LARGE">Extra Large</option>
          </select>
        </div>
        <div className="form-group">
          <label htmlFor="quantity">Quantity</label>
          <input
            type="number"
            id="quantity"
            min="1"
            value={quantity}
            onChange={(e) => setQuantity(parseInt(e.target.value))}
          />
        </div>
        <button type="submit" disabled={loading}>
          {loading ? 'Placing Order...' : 'Place Order'}
        </button>
      </form>
    </div>
  );
}

export default PlaceOrder;