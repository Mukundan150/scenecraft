import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Header from "./components/Header";
import Dashboard from "./components/Dashboard";
import CreateProject from "./components/CreateProject";
import StoryboardViewer from "./components/StoryboardViewer";
import ScriptInput from "./components/ScriptInput";
import Landing from "./components/Landing";
import Login from "./components/Login";
import Signup from "./components/Signup";
import "./components/Header.css";
import "./components/Dashboard.css";
import "./components/CreateProject.css";
import "./components/StoryboardViewer.css";

export default function App() {
  return (
    <Router>
      <Header />
      <div>
        <Routes>
          <Route path="/" element={<Landing />} />
          <Route path="/login" element={<Login />} />
          <Route path="/signup" element={<Signup />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/create" element={<CreateProject />} />
          <Route path="/script/:projectId" element={<ScriptInput />} />
          <Route path="/storyboard/:storyboardId" element={<StoryboardViewer />} />
        </Routes>
      </div>
    </Router>
  );
}
