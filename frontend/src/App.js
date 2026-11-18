import SentimentAnalyzer from "./SentimentAnalyzer";
import YTSentimentAnalyzer from "./YTSentimentAnalyzer";

import FacebookSentimentAnalyzer from "./FacebookSentimentAnalyzer";
import React from "react";
import { Route, Routes, Link, useLocation } from "react-router-dom";
import "./App.css";

function App() {
  const location = useLocation();

  return (
    <div className="app-container">
      <nav className="navbar">
        <div className="nav-brand">SentimentAI</div>
        <ul className="nav-links">
          <li className={location.pathname === "/Twitter" || location.pathname === "/" ? "active" : ""}>
            <Link to="/Twitter">Twitter</Link>
          </li>
          <li className={location.pathname === "/Facebook" ? "active" : ""}>
            <Link to="/Facebook">Facebook</Link>
          </li>
          <li className={location.pathname === "/YouTube" ? "active" : ""}>
            <Link to="/YouTube">YouTube</Link>
          </li>

        </ul>
      </nav>

      <main className="main-content">
        <Routes>
          <Route path="/" Component={SentimentAnalyzer} />
          <Route exact path="/Twitter" Component={SentimentAnalyzer} />
          <Route path="/Facebook" Component={FacebookSentimentAnalyzer} />
          <Route path="/YouTube" Component={YTSentimentAnalyzer} />

        </Routes>
      </main>
    </div>
  );
}

export default App;
