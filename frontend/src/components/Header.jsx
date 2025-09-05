import React from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import "./Header.css";

import { supabase } from "../supabaseClient";

export default function Header() {
  const location = useLocation();
  const navigate = useNavigate();
  const isAuthenticated = !!localStorage.getItem("token");

  // Don't show the header on the landing, login, or signup pages
  if (["/", "/login", "/signup"].includes(location.pathname)) {
    return null;
  }

  const handleLogout = async () => {
    await supabase.auth.signOut();
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <header className="header">
      <div className="header-logo">
        <Link to="/dashboard">Cini</Link>
      </div>
      <nav className="header-nav">
        {isAuthenticated ? (
          <>
            <Link to="/dashboard" className="header-link">
              Dashboard
            </Link>
            <Link to="/create" className="header-link">
              Create Project
            </Link>
            <button
              onClick={handleLogout}
              className="header-link logout-btn"
            >
              Logout
            </button>
          </>
        ) : (
          <Link to="/login" className="header-link">
            Login
          </Link>
        )}
      </nav>
    </header>
  );
}
