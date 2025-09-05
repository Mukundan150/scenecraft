

import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { projectService } from '../services/database.js';
import './CreateProject.css';

export default function CreateProject() {
  const [title, setTitle] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    
    try {
      // Create project in database
      const project = await projectService.createProject({
        title: title
      });
      
      // Navigate to script input with the real project ID
      navigate(`/script/${project.id}`, { state: { title: project.title } });
    } catch (error) {
      console.error('Error creating project:', error);
      setError('Failed to create project. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="create-main">
      <Link to="/dashboard" className="back-link">&lt; Back to Dashboard</Link>
      <h2 className="create-title">Create New Project</h2>
      <p className="create-desc">Start by giving your project a title.</p>
      <form className="create-form" onSubmit={handleSubmit}>
        <fieldset className="create-fieldset">
          <legend className="create-legend">Project Information</legend>
          <label className="create-label">Project Title *</label>
          <input 
            className="create-input" 
            placeholder="e.g., My Awesome Film" 
            required 
            value={title} 
            onChange={e => setTitle(e.target.value)} 
          />
        </fieldset>
        <div className="create-btn-row">
          <button type="button" className="create-cancel" onClick={() => navigate("/dashboard")}>Cancel</button>
          <button type="submit" className="create-submit" disabled={loading}>
            {loading ? 'Creating...' : 'Next: Add Script'}
          </button>
        </div>
        {error && <div className="create-error">{error}</div>}
      </form>
    </main>
  );
}
