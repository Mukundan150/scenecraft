import React, { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import { projectService, migrationService, storyboardService } from "../services/database.js";
import "./Dashboard.css";

export default function Dashboard() {
  const [projects, setProjects] = useState([]);
  const [projectStoryboards, setProjectStoryboards] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadProjects();
  }, []);

  const loadProjects = async () => {
    try {
      setLoading(true);
      
      // First, try to migrate any localStorage projects
      await migrationService.migrateLocalStorageProjects();
      
      // Then load projects from database
      const dbProjects = await projectService.getProjects();
      setProjects(dbProjects);
      
      // Load storyboards for each project
      const storyboardsMap = {};
      for (const project of dbProjects) {
        try {
          const storyboards = await storyboardService.getStoryboards(project.id);
          storyboardsMap[project.id] = storyboards || [];
        } catch (err) {
          console.error(`Error loading storyboards for project ${project.id}:`, err);
          storyboardsMap[project.id] = [];
        }
      }
      setProjectStoryboards(storyboardsMap);
      
    } catch (error) {
      console.error('Error loading projects:', error);
      setError('Failed to load projects. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteProject = async (projectId, projectTitle) => {
    const confirmDelete = window.confirm(
      `Are you sure you want to delete "${projectTitle}"? This action cannot be undone.`
    );
    
    if (!confirmDelete) return;

    try {
      await projectService.deleteProject(projectId);
      // Remove from local state immediately for better UX
      setProjects(projects.filter(project => project.id !== projectId));
    } catch (error) {
      console.error('Error deleting project:', error);
      alert('Failed to delete project. Please try again.');
    }
  };

  if (loading) {
    return (
      <main className="dashboard-main">
        <div className="dashboard-header">
          <h2 className="dashboard-title">Projects</h2>
        </div>
        <div className="dashboard-loading">Loading projects...</div>
      </main>
    );
  }

  if (error) {
    return (
      <main className="dashboard-main">
        <div className="dashboard-header">
          <h2 className="dashboard-title">Projects</h2>
        </div>
        <div className="dashboard-error">
          <p>{error}</p>
          <button onClick={loadProjects} className="dashboard-retry-btn">
            Retry
          </button>
        </div>
      </main>
    );
  }

  return (
    <main className="dashboard-main">
      <div className="dashboard-header">
        <h2 className="dashboard-title">Projects</h2>
        <Link to="/create" className="dashboard-create-btn">
          + Create New Project
        </Link>
      </div>
      <div className="dashboard-grid">
        {projects.length > 0 ? (
          projects.map((project) => (
            <div className="project-card" key={project.id}>
              <div className="project-card-header">
                <div className="project-card-img-placeholder"></div>
                <button 
                  className="project-card-delete-btn"
                  onClick={() => handleDeleteProject(project.id, project.title)}
                  title="Delete Project"
                >
                  ✕
                </button>
              </div>
              <div className="project-card-info">
                <h3 className="project-card-title">{project.title}</h3>
                <p className="project-card-date">
                  Created on: {new Date(project.created_at).toLocaleDateString()}
                </p>
                
                {/* Show storyboards for this project */}
                {projectStoryboards[project.id] && projectStoryboards[project.id].length > 0 && (
                  <div className="project-storyboards">
                    <h4 className="storyboards-title">Storyboards ({projectStoryboards[project.id].length})</h4>
                    <div className="storyboards-list">
                      {projectStoryboards[project.id].slice(0, 3).map((storyboard, index) => (
                        <Link 
                          key={storyboard.id} 
                          to={`/storyboard/${storyboard.id}`}
                          className="storyboard-link"
                          title={`View storyboard created on ${new Date(storyboard.created_at).toLocaleDateString()}`}
                        >
                          📋 Storyboard {index + 1}
                        </Link>
                      ))}
                      {projectStoryboards[project.id].length > 3 && (
                        <span className="storyboards-more">+{projectStoryboards[project.id].length - 3} more</span>
                      )}
                    </div>
                  </div>
                )}
                
                <div className="project-card-actions">
                  <Link to={`/script/${project.id}`} className="project-card-btn view">
                    View/Edit
                  </Link>
                  <button className="project-card-btn export">Export</button>
                </div>
              </div>
            </div>
          ))
        ) : (
          <div className="dashboard-empty">
            <h3>No projects yet.</h3>
            <p>Click "Create New Project" to get started.</p>
          </div>
        )}
      </div>
    </main>
  );
}
