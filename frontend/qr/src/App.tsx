import { useState } from "react";
import "./App.css";

function App() {
  const [url, seturl] = useState("");
  const [qrImage, setQrImage] = useState("");

  const generateQR = async () => {
    const response = await fetch(`${import.meta.env.VITE_API_URL.replace(/\/+$/, "")}/generate-qr`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ url: url })
    });

    const image = await response.blob();

    const imageUrl = URL.createObjectURL(image);

    setQrImage(imageUrl);
  };

  return (
    <div>
      <h1>QR Code Generator</h1>

      <input
        type="text"
        placeholder="Enter URL"
        value={url}
        onChange={(e) => seturl(e.target.value)}
      />

      <button onClick={generateQR}>Generate QR</button>

      {qrImage && (
        <img src={qrImage} alt="Generated QR Code" />
      )}
    </div>
  );
}

export default App;