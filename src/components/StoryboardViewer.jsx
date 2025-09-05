import React, { useState, useEffect } from "react";
import { useLocation, useParams, Link } from "react-router-dom";
import { storyboardService } from "../services/database.js";
import "./StoryboardViewer.css";

export default function StoryboardViewer() {
  const location = useLocation();
  const { storyboardId } = useParams();
  const [storyboardData, setStoryboardData] = useState(location.state?.storyboardData || null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    // If we don't have storyboard data but have an ID, try to load from database
    const loadStoryboardFromDatabase = async () => {
      setLoading(true);
      setError(null);
      
      try {
        // First try to load from Supabase database
        const dbStoryboard = await storyboardService.getStoryboard(storyboardId);
        if (dbStoryboard && dbStoryboard.scenes) {
          setStoryboardData({
            scenes: dbStoryboard.scenes,
            storyboard_id: dbStoryboard.id,
            project_title: dbStoryboard.projects?.title
          });
          return;
        }
      } catch (dbError) {
        console.log('Storyboard not found in database, trying Flask backend...', dbError.message);
      }

      try {
        // Fallback: try to load from Flask backend
        const response = await fetch(`http://localhost:5000/storyboard/${storyboardId}`);
        if (response.ok) {
          const data = await response.json();
          setStoryboardData(data);
        } else {
          setError('Storyboard not found');
        }
      } catch (flaskError) {
        console.error('Error loading from Flask:', flaskError);
        setError('Failed to load storyboard');
      } finally {
        setLoading(false);
      }
    };

    if (!storyboardData && storyboardId) {
      loadStoryboardFromDatabase();
    }
  }, [storyboardId, storyboardData]);

  if (loading) {
    return (
      <main className="storyboard-main">
        <Link to="/dashboard" className="back-link">
          &lt; Back to Dashboard
        </Link>
        <h2 className="storyboard-title">Loading Storyboard...</h2>
        <div className="loading-spinner">🔄 Loading your storyboard...</div>
      </main>
    );
  }

  if (error) {
    return (
      <main className="storyboard-main">
        <Link to="/dashboard" className="back-link">
          &lt; Back to Dashboard
        </Link>
        <h2 className="storyboard-title">Storyboard Not Found</h2>
        <p>{error}</p>
        <p>Please create a new project or check the storyboard ID.</p>
      </main>
    );
  }

  if (!storyboardData || !storyboardData.scenes) {
    return (
      <main className="storyboard-main">
        <Link to="/dashboard" className="back-link">
          &lt; Back to Dashboard
        </Link>
        <h2 className="storyboard-title">Storyboard Not Found</h2>
        <p>
          Could not find the storyboard data. Please create a new project first.
        </p>
      </main>
    );
  }

  const { scenes } = storyboardData;

  return (
    <main className="storyboard-main">
      <Link to="/dashboard" className="back-link">
        &lt; Back to Dashboard
      </Link>
      <h2 className="storyboard-title">Generated Storyboard</h2>
      <div className="storyboard-grid-container">
        <div className="storyboard-grid">
          {scenes.map((scene, index) => (
            <div className="scene-card" key={index}>
              <div className="scene-image-container">
                <img
                  src={`data:image/png;base64,${scene.image}`}
                  alt={`Visual for "${scene.text}"`}
                  className="scene-image"
                />
              </div>
              <div className="scene-info">
                <h3 className="scene-number">Scene {index + 1}</h3>
                <p className="scene-description">{scene.text}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </main>
  );
}
