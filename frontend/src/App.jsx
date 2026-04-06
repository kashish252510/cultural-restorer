import React, { useState } from "react";
import Upload from "./Upload.jsx";


function App() {
  const [file, setFile] = useState(null);
  const [processedImage, setProcessedImage] = useState(null);

  const sendToBackend = async () => {
    if (!file) {
      alert("Please upload or scan an image first");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();

      // ✅ Correct URL (important)
      setProcessedImage(`http://127.0.0.1:8000${data.processed}`);
    } catch (error) {
      console.error("Error:", error);
    }
  };

  return (
    <div style={{ textAlign: "center" }}>
      <h1>📜 Cultural Restorer</h1>

      {/* Upload + Scan */}
      <Upload setFile={setFile} />
      

      <br />
      <button onClick={sendToBackend}>Process Image 🧠</button>

      {/* Original Image */}
      {file && (
        <div>
          <h3>Original Image 👀</h3>
          <img
            src={URL.createObjectURL(file)}
            alt="original"
            width="300"
          />
        </div>
      )}

      {/* Processed Image */}
      {processedImage && (
        <div>
          <h3>Processed Image 🧠</h3>
          <button>Preprocess</button>
          <img src={processedImage} alt="processed" width="300" />
        </div>
      )}
    </div>
  );
}

export default App;