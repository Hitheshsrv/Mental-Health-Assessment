import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Container,
  Paper,
  Typography,
  Grid,
  Button,
  Box,
  CircularProgress,
  Chip,
  Divider
} from '@mui/material';
import { useApp } from '../context/AppContext';

interface EmotionScore {
  label: string;
  score: number;
  color: string;
}

const Results = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { analyses, loading } = useApp();

  const analysis = analyses.find(a => a.id === Number(id));

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="80vh">
        <CircularProgress />
      </Box>
    );
  }

  if (!analysis) {
    return (
      <Container>
        <Typography color="error" align="center">
          Analysis not found
        </Typography>
        <Box display="flex" justifyContent="center" mt={2}>
          <Button variant="contained" onClick={() => navigate('/analysis')}>
            Start New Analysis
          </Button>
        </Box>
      </Container>
    );
  }

  const sentimentScore = analysis.results?.sentiment?.transformer_sentiment?.score || 0;
  const emotions = analysis.results?.emotions || {};
  
  const emotionScores: EmotionScore[] = Object.entries(emotions).map(([label, score]) => ({
    label,
    score: score as number,
    color: getEmotionColor(label)
  }));

  return (
    <Container maxWidth="lg">
      <Box mb={4}>
        <Button onClick={() => navigate(-1)}>
          Back
        </Button>
      </Box>

      <Typography variant="h4" component="h1" gutterBottom>
        Analysis Results
      </Typography>

      <Grid container spacing={3}>
        {/* Text Content */}
        <Grid item xs={12}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Analyzed Text
            </Typography>
            <Typography variant="body1">
              {analysis.text}
            </Typography>
          </Paper>
        </Grid>

        {/* Sentiment Score */}
        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Overall Sentiment
            </Typography>
            <Box display="flex" alignItems="center" justifyContent="center" p={2}>
              <Typography variant="h3" color={getSentimentColor(sentimentScore)}>
                {(sentimentScore * 100).toFixed(1)}%
              </Typography>
            </Box>
            <Typography variant="body2" align="center" color="text.secondary">
              {getSentimentLabel(sentimentScore)}
            </Typography>
          </Paper>
        </Grid>

        {/* Emotions */}
        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Emotional Analysis
            </Typography>
            <Box display="flex" flexWrap="wrap" gap={1}>
              {emotionScores.map((emotion) => (
                <Chip
                  key={emotion.label}
                  label={`${emotion.label}: ${(emotion.score * 100).toFixed(1)}%`}
                  sx={{
                    bgcolor: emotion.color,
                    color: 'white',
                  }}
                />
              ))}
            </Box>
          </Paper>
        </Grid>

        {/* Mental Health Indicators */}
        <Grid item xs={12}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Mental Health Indicators
            </Typography>
            {analysis.results?.mental_health_indicators ? (
              <Grid container spacing={2}>
                {Object.entries(analysis.results.mental_health_indicators).map(([category, score]) => (
                  <Grid item xs={12} sm={6} md={3} key={category}>
                    <Paper elevation={1} sx={{ p: 2 }}>
                      <Typography variant="subtitle1" gutterBottom>
                        {category.charAt(0).toUpperCase() + category.slice(1)}
                      </Typography>
                      <Typography variant="h5" color={getIndicatorColor(score as number)}>
                        {((score as number) * 100).toFixed(1)}%
                      </Typography>
                    </Paper>
                  </Grid>
                ))}
              </Grid>
            ) : (
              <Typography color="text.secondary">
                No indicators available
              </Typography>
            )}
          </Paper>
        </Grid>
      </Grid>

      <Box mt={4}>
        <Divider />
        <Typography variant="body2" color="text.secondary" sx={{ mt: 2 }}>
          Analysis completed on {new Date(analysis.timestamp).toLocaleString()}
        </Typography>
        <Typography variant="caption" color="error" sx={{ display: 'block', mt: 1 }}>
          Note: This is a research prototype for educational purposes only. Do not use for medical diagnosis or treatment decisions.
        </Typography>
      </Box>
    </Container>
  );
};

// Helper functions
function getSentimentColor(score: number): string {
  if (score >= 0.6) return 'success.main';
  if (score >= 0.4) return 'info.main';
  return 'error.main';
}

function getSentimentLabel(score: number): string {
  if (score >= 0.6) return 'Positive';
  if (score >= 0.4) return 'Neutral';
  return 'Negative';
}

function getEmotionColor(emotion: string): string {
  const colors: { [key: string]: string } = {
    joy: '#4caf50',
    sadness: '#2196f3',
    anger: '#f44336',
    fear: '#9c27b0',
    surprise: '#ff9800',
    disgust: '#795548'
  };
  return colors[emotion] || '#757575';
}

function getIndicatorColor(score: number): string {
  if (score <= 0.3) return 'success.main';
  if (score <= 0.6) return 'warning.main';
  return 'error.main';
}

export default Results;