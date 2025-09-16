// components/Navbar.js
import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

function Navbar() {
  const { user, logout } = useAuth();

  const handleLogout = () => {
    logout();
  };

  return (
    <nav className="navbar">
      <div className="nav-container">
        <Link to="/" className="nav-logo">
          Pizza App
        </Link>
        <div className="nav-menu">
          {user ? (
            <>
              <Link to="/orders" className="nav-link">
                My Orders
              </Link>
              <Link to="/place-order" className="nav-link">
                Order Pizza
              </Link>
              <Link to="/order-status" className="nav-link">
                Order Status
              </Link>
              <span className="nav-user">Welcome, {user.username}</span>
              <button onClick={handleLogout} className="nav-link logout-btn">
                Logout
              </button>
            </>
          ) : (
            <>
              <Link to="/login" className="nav-link">
                Login
              </Link>
              <Link to="/signup" className="nav-link">
                Sign Up
              </Link>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}

export default Navbar;