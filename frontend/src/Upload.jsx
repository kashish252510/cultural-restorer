import React from "react";

function Upload({ setFile }) {
  const handleChange = (e) => {
    const file = e.target.files[0];
    setFile(file);
  };

  return (
    <div>
      <h3>Upload Image 📁</h3>
      <input type="file" accept="image/*" onChange={handleChange} />
    </div>
  );
}

export default Upload;