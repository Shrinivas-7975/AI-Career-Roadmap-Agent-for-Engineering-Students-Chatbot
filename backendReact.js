import { useState } from "react";

function App() {
  const [roadmap, setRoadmap] = useState("");

  async function generateRoadmap() {
    const response = await fetch(
      "http://localhost:8000/generate-roadmap",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          name: "Shreyas",
          branch: "CSE",
          year: 2,
          interests: ["AI", "Web Development"],
          career_goal: "AI Engineer"
        }),
      }
    );

    const data = await response.json();
    setRoadmap(data.roadmap);
  }

  return (
    <div>
      <h1>AI Career Roadmap Agent</h1>
      <button onClick={generateRoadmap}>
        Generate Roadmap
      </button>

      <pre>{roadmap}</pre>
    </div>
  );
}

export default App;