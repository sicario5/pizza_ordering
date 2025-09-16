import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import Navbar from './components/Navbar';
import Login from './components/Login';
import Signup from './components/Signup';
import Orders from './components/Orders';
import PlaceOrder from './components/PlaceOrder';
import OrderStatus from './components/OrderStatus';
import './App.css';

function AppContent() {
  const { user, loading } = useAuth();

  if (loading) {
    return <div className="loading">Loading...</div>;
  }

  return (
    <div className="App">
      <Navbar />
      <div className="container">
        <Routes>
          <Route 
            path="/" 
            element={user ? <Navigate to="/orders" /> : <Navigate to="/login" />} 
          />
          <Route 
            path="/login" 
            element={user ? <Navigate to="/orders" /> : <Login />} 
          />
          <Route 
            path="/signup" 
            element={user ? <Navigate to="/orders" /> : <Signup />} 
          />
          <Route 
            path="/orders" 
            element={user ? <Orders /> : <Navigate to="/login" />} 
          />
          <Route 
            path="/place-order" 
            element={user ? <PlaceOrder /> : <Navigate to="/login" />} 
          />
          <Route 
            path="/order-status" 
            element={user ? <OrderStatus /> : <Navigate to="/login" />} 
          />
        </Routes>
      </div>
    </div>
  );
}

function App() {
  return (
    <Router>
      <AuthProvider>
        <AppContent />
      </AuthProvider>
    </Router>
  );
}

export default App;