import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';

function OrderStatus() {
  const [orderId, setOrderId] = useState('');
  const [order, setOrder] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const { tokens } = useAuth();

  // Helper function to extract value from ChoiceType object
  const getValue = (field) => {
    if (typeof field === 'object' && field !== null && 'value' in field) {
      return field.value;
    }
    return field;
  };

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!orderId) return;
    
    setLoading(true);
    setError('');
    
    try {
      const response = await fetch(`http://localhost:8000/orders/user/orders/${orderId}`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${tokens.access}`
        }
      });

      if (response.ok) {
        const data = await response.json();
        setOrder(data);
      } else {
        setError('Order not found');
        setOrder(null);
      }
    } catch (error) {
      setError('Network error. Please try again.');
      setOrder(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="order-status-container">
      <h2>Check Order Status</h2>
      <form onSubmit={handleSearch} className="search-form">
        <div className="form-group">
          <label htmlFor="orderId">Order ID</label>
          <input
            type="text"
            id="orderId"
            value={orderId}
            onChange={(e) => setOrderId(e.target.value)}
            placeholder="Enter order ID"
          />
        </div>
        <button type="submit" disabled={loading}>
          {loading ? 'Searching...' : 'Search'}
        </button>
      </form>
      
      {error && <div className="error-message">{error}</div>}
      
      {order && (
        <div className="order-details">
          <h3>Order #{order.id}</h3>
          <p><strong>Size:</strong> {getValue(order.pizza_size)}</p>
          <p><strong>Quantity:</strong> {order.quantity}</p>
          <p><strong>Status:</strong> {getValue(order.order_status)}</p>
        </div>
      )}
    </div>
  );
}

export default OrderStatus;