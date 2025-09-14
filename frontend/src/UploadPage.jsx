 import React, { useState } from 'react';
import axios from 'axios';

function UploadPage() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [responseData, setResponseData] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    setSelectedFile(e.target.files[0]);
    setResponseData(null);
    setError('');
  };

  const handleUpload = async () => {
    if (!selectedFile) {
      setError('Please select a resume file.');
      return;
    }

    if (selectedFile.size > 5 * 1024 * 1024) {
      setError('File size exceeds 5MB limit.');
      return;
    }

    setLoading(true);
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const response = await axios.post(`${import.meta.env.VITE_API_URL}/api/upload`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      setResponseData(response.data);
      setError('');
    } catch (err) {
      console.error('Upload error:', err);
      setError(err.response?.data?.detail || 'Server error. Please try again later.');
      setResponseData(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{
      fontFamily: 'Segoe UI, sans-serif',
      maxWidth: '900px',
      margin: 'auto',
      padding: '2rem'
    }}>
      <h1 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>Resume Analyzer</h1>
      <p style={{ color: '#555', marginBottom: '2rem' }}>
        Upload your resume to get instant feedback and improvement suggestions.
      </p>

      <div style={{
        border: '2px dashed #ccc',
        borderRadius: '10px',
        padding: '1.5rem',
        backgroundColor: '#fafafa',
        marginBottom: '1rem'
      }}>
        <label htmlFor="resume" style={{ fontWeight: 'bold' }}>Select PDF Resume:</label>
        <input
          id="resume"
          type="file"
          accept=".pdf"
          onChange={handleFileChange}
          style={{ display: 'block', marginTop: '0.5rem' }}
        />
        {selectedFile && (
          <p style={{ marginTop: '0.5rem' }}>
            <strong>Selected file:</strong> {selectedFile.name}
          </p>
        )}
      </div>

      <div style={{ marginBottom: '1rem' }}>
        <button
          onClick={handleUpload}
          style={{
            padding: '0.6rem 1.2rem',
            backgroundColor: '#0078D4',
            color: '#fff',
            border: 'none',
            borderRadius: '5px',
            cursor: 'pointer',
            marginRight: '1rem'
          }}
        >
          Upload
        </button>
        <button
          onClick={() => {
            setSelectedFile(null);
            setResponseData(null);
            setError('');
          }}
          style={{
            padding: '0.6rem 1.2rem',
            backgroundColor: '#f3f3f3',
            color: '#333',
            border: '1px solid #ccc',
            borderRadius: '5px',
            cursor: 'pointer'
          }}
        >
          Reset
        </button>
      </div>

      {loading && <p style={{ color: '#555' }}>Analyzing resume...</p>}

      {error && (
        <div style={{
          backgroundColor: '#ffe6e6',
          color: '#b30000',
          padding: '1rem',
          borderRadius: '8px',
          marginBottom: '1rem'
        }}>
          <p>{typeof error === 'string' ? error : error?.detail || JSON.stringify(error)}</p>
          {selectedFile && (
            <button
              onClick={handleUpload}
              style={{
                marginTop: '0.5rem',
                padding: '0.5rem 1rem',
                backgroundColor: '#0078D4',
                color: '#fff',
                border: 'none',
                borderRadius: '5px',
                cursor: 'pointer'
              }}
            >
              Try Again
            </button>
          )}
        </div>
      )}

      {responseData && (
        <div style={{ marginTop: '2rem' }}>
          <div style={{
            backgroundColor: '#f4f4f4',
            padding: '1rem',
            borderRadius: '8px',
            marginBottom: '1rem'
          }}>
            <h3>Extracted Data</h3>
            {responseData.extracted_data?.error ? (
              <p style={{ color: 'red' }}>{responseData.extracted_data.error}</p>
            ) : (
              <pre>{JSON.stringify(responseData.extracted_data, null, 2)}</pre>
            )}
          </div>

          <div style={{
            backgroundColor: '#e8f5e9',
            padding: '1rem',
            borderRadius: '8px'
          }}>
            <h3>LLM Analysis</h3>
            {responseData.llm_analysis?.error ? (
              <p style={{ color: 'red' }}>{responseData.llm_analysis.error}</p>
            ) : (
              <pre>{JSON.stringify(responseData.llm_analysis, null, 2)}</pre>
            )}
          </div>
        </div>
      )}
    </div>
  );
}

export default UploadPage;