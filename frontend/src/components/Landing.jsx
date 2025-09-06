import React from 'react';
import { Link } from 'react-router-dom';
import './Landing.css';

export default function Landing() {
  return (
    <div className="landing-container">
      <div className="landing-content">
        <h1 className="landing-title">Cini Storyboard Generator</h1>
        <p className="landing-subtitle">
          Bring your stories to life. Effortlessly create stunning storyboards from your scripts.
        </p>
        <div className="landing-buttons">
          <Link to="/login" className="landing-btn login-btn">Login</Link>
          <Link to="/signup" className="landing-btn signup-btn">Sign Up</Link>
        </div>
      </div>
    </div>
  );
}
