import React, { useState, useEffect } from "react";
import { useLocation, useNavigate, useParams, Link } from "react-router-dom";
import { projectService, storyboardService } from "../services/database.js";
import "./ScriptInput.css";

export default function ScriptInput() {
  const { projectId } = useParams();
  const location = useLocation();
  const navigate = useNavigate();
  const { title } = location.state || { title: "New Project" };

  const [script, setScript] = useState("");
  const [aspectRatio, setAspectRatio] = useState("16:9");
  const [aiProvider, setAiProvider] = useState("huggingface"); // Default to Hugging Face
  const [loading, setLoading] = useState(false);
  const [project, setProject] = useState(null);

  useEffect(() => {
    // Load project details if available
    const loadProjectData = async () => {
      try {
        if (projectId && !projectId.startsWith('proj_')) {
          const projectData = await projectService.getProject(projectId);
          setProject(projectData);
          if (projectData.script) {
            setScript(projectData.script);
          }
        }
      } catch (error) {
        console.error('Error loading project:', error);
      }
    };
    
    loadProjectData();
  }, [projectId]);

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (event) => {
        setScript(event.target.result);
      };
      reader.readAsText(file);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!script.trim()) return;
    setLoading(true);
    
    try {
      // First, update the project with the script
      if (projectId && !projectId.startsWith('proj_')) {
        await projectService.updateProject(projectId, { script });
      }
      
      // Generate storyboard with AI provider
      const res = await fetch("http://localhost:5000/generate_storyboard", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ 
          script, 
          aspectRatio,
          ai_provider: aiProvider 
        }),
      });
      
      const data = await res.json();
      
      if (data.storyboard_id) {
        // Save storyboard to database if we have a real project ID
        if (projectId && !projectId.startsWith('proj_')) {
          try {
            await storyboardService.createStoryboard(
              projectId, 
              data.scenes, 
              { 
                aspect_ratio: aspectRatio,
                flask_storyboard_id: data.storyboard_id 
              }
            );
          } catch (dbError) {
            console.error('Error saving to database:', dbError);
            // Continue anyway, we still have the Flask storyboard
          }
        }
        
        // Navigate to storyboard viewer
        navigate(`/storyboard/${data.storyboard_id}`, {
          state: { storyboardData: data },
        });
      } else {
        alert(
          "Failed to generate storyboard. Please check the script and try again."
        );
        console.error("Server response error:", data);
      }
    } catch (err) {
      alert("An error occurred while generating the storyboard.");
      console.error("Fetch error:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="script-main">
      <Link to="/dashboard" className="back-link">
        &lt; Back to Dashboard
      </Link>
      <h2 className="script-title">Add Script for "{project?.title || title}"</h2>
      <p className="script-desc">
        You can type your script, paste it, or upload a .txt file.
      </p>
      <form className="script-form" onSubmit={handleSubmit}>
        <fieldset className="script-fieldset">
          <legend className="script-legend">Script and Settings</legend>
          <label className="script-label">Script</label>
          <textarea
            className="script-input-textarea"
            placeholder="Scene 1: A cat sits on a mat.\nScene 2: The cat looks up."
            required
            value={script}
            onChange={(e) => setScript(e.target.value)}
            rows="10"
          />
          <div className="script-upload-container">
            <span>OR</span>
            <input
              type="file"
              id="script-file"
              className="script-file-input"
              accept=".txt"
              onChange={handleFileChange}
            />
            <label htmlFor="script-file" className="script-file-label">
              Upload Script File (.txt)
            </label>
          </div>
          <label className="script-label">Aspect Ratio</label>
          <select
            className="script-input"
            required
            value={aspectRatio}
            onChange={(e) => setAspectRatio(e.target.value)}
          >
            <option value="16:9">16:9 (Widescreen)</option>
            <option value="4:3">4:3 (Standard)</option>
            <option value="9:16">9:16 (Vertical)</option>
            <option value="1:1">1:1 (Square)</option>
          </select>
          
          <label className="script-label">AI Image Generator</label>
          <select
            className="script-input"
            value={aiProvider}
            onChange={(e) => setAiProvider(e.target.value)}
          >
            <option value="huggingface">🤗 Hugging Face (Recommended)</option>
            <option value="auto">🔄 Auto (Try all providers)</option>
            <option value="openai">🎨 OpenAI DALL-E (Requires API key)</option>
            <option value="stability">⚡ Stability AI (Requires API key)</option>
            <option value="replicate">🔄 Replicate (Requires API key)</option>
          </select>
        </fieldset>
        <div className="script-btn-row">
          <button
            type="button"
            className="script-cancel"
            onClick={() => navigate("/dashboard")}
          >
            Cancel
          </button>
          <button
            type="submit"
            className="script-submit"
            disabled={loading}
          >
            {loading ? "Generating..." : "Generate Storyboard"}
          </button>
        </div>
      </form>
    </main>
  );
}
