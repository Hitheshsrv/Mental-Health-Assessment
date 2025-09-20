import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container,
  Paper,
  Typography,
  TextField,
  Button,
  Box,
  Alert,
  CircularProgress
} from '@mui/material';
import { useApp } from '../context/AppContext';

const Analysis = () => {
  const navigate = useNavigate();
  const { addAnalysis, loading, setLoading, error, setError } = useApp();
  const [text, setText] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!text.trim()) {
      setError('Please enter some text to analyze');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await fetch('http://localhost:8000/api/v1/analysis/text', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
      });

      if (!response.ok) {
        throw new Error('Failed to analyze text');
      }

      const data = await response.json();
      
      const analysis = {
        id: Date.now(),  // Temporary ID until we implement proper backend
        text,
        results: data,
        timestamp: new Date().toISOString(),
      };

      addAnalysis(analysis);
      navigate(`/results/${analysis.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container maxWidth="md">
      <Typography variant="h4" component="h1" gutterBottom>
        New Analysis
      </Typography>

      <Paper elevation={2} sx={{ p: 3 }}>
        <form onSubmit={handleSubmit}>
          <TextField
            fullWidth
            multiline
            rows={6}
            label="Enter text to analyze"
            value={text}
            onChange={(e) => setText(e.target.value)}
            disabled={loading}
            sx={{ mb: 2 }}
          />

          {error && (
            <Alert severity="error" sx={{ mb: 2 }}>
              {error}
            </Alert>
          )}

          <Box sx={{ display: 'flex', justifyContent: 'flex-end' }}>
            <Button
              type="submit"
              variant="contained"
              disabled={loading || !text.trim()}
              startIcon={loading && <CircularProgress size={20} color="inherit" />}
            >
              {loading ? 'Analyzing...' : 'Analyze'}
            </Button>
          </Box>
        </form>
      </Paper>

      <Typography variant="body2" color="text.secondary" sx={{ mt: 4 }}>
        Note: This is a research prototype for educational purposes only. Do not use for medical diagnosis or treatment decisions.
      </Typography>
    </Container>
  );
};

export default Analysis;