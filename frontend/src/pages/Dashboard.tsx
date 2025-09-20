import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container,
  Grid,
  Paper,
  Typography,
  Card,
  CardContent,
  CircularProgress,
  Box
} from '@mui/material';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js';
import { Line } from 'react-chartjs-2';
import { useApp } from '../context/AppContext';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

const Dashboard = () => {
  const navigate = useNavigate();
  const { analyses, loading, error } = useApp();
  const [chartData, setChartData] = useState<any>(null);

  useEffect(() => {
    if (analyses.length > 0) {
      // Prepare data for charts
      const dates = analyses.map(a => new Date(a.timestamp).toLocaleDateString());
      const sentimentScores = analyses.map(a => a.results?.sentiment?.transformer_sentiment?.score || 0);

      setChartData({
        labels: dates,
        datasets: [
          {
            label: 'Sentiment Score',
            data: sentimentScores,
            borderColor: 'rgb(75, 192, 192)',
            tension: 0.1
          }
        ]
      });
    }
  }, [analyses]);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" alignItems="center" minHeight="80vh">
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Container>
        <Typography color="error" align="center">
          {error}
        </Typography>
      </Container>
    );
  }

  return (
    <Container maxWidth="lg">
      <Typography variant="h4" component="h1" gutterBottom>
        Dashboard
      </Typography>

      <Grid container spacing={3}>
        {/* Summary Cards */}
        <Grid item xs={12} md={4}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Total Analyses
            </Typography>
            <Typography variant="h3">
              {analyses.length}
            </Typography>
          </Paper>
        </Grid>

        <Grid item xs={12} md={4}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Latest Analysis
            </Typography>
            <Typography>
              {analyses.length > 0
                ? new Date(analyses[analyses.length - 1].timestamp).toLocaleDateString()
                : 'No analyses yet'}
            </Typography>
          </Paper>
        </Grid>

        <Grid item xs={12} md={4}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Average Sentiment
            </Typography>
            <Typography variant="h3">
              {analyses.length > 0
                ? (analyses.reduce((acc, curr) => acc + (curr.results?.sentiment?.transformer_sentiment?.score || 0), 0) / analyses.length).toFixed(2)
                : 'N/A'}
            </Typography>
          </Paper>
        </Grid>

        {/* Sentiment Trend Chart */}
        <Grid item xs={12}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6" gutterBottom>
              Sentiment Trend
            </Typography>
            {chartData ? (
              <Line
                data={chartData}
                options={{
                  responsive: true,
                  plugins: {
                    legend: {
                      position: 'top' as const,
                    },
                    title: {
                      display: true,
                      text: 'Sentiment Analysis Over Time'
                    }
                  }
                }}
              />
            ) : (
              <Typography align="center">
                No data available
              </Typography>
            )}
          </Paper>
        </Grid>

        {/* Recent Analyses */}
        <Grid item xs={12}>
          <Typography variant="h6" gutterBottom>
            Recent Analyses
          </Typography>
          <Grid container spacing={2}>
            {analyses.slice(-3).reverse().map((analysis) => (
              <Grid item xs={12} sm={4} key={analysis.id}>
                <Card
                  sx={{ cursor: 'pointer' }}
                  onClick={() => navigate(`/results/${analysis.id}`)}
                >
                  <CardContent>
                    <Typography variant="subtitle2" color="text.secondary">
                      {new Date(analysis.timestamp).toLocaleString()}
                    </Typography>
                    <Typography noWrap>
                      {analysis.text.substring(0, 100)}...
                    </Typography>
                  </CardContent>
                </Card>
              </Grid>
            ))}
          </Grid>
        </Grid>
      </Grid>
    </Container>
  );
};

export default Dashboard;