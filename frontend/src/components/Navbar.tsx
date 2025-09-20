import React from 'react';
import { Link as RouterLink } from 'react-router-dom';
import {
  AppBar,
  Toolbar,
  Typography,
  Button,
  Link,
  Container
} from '@mui/material';
import { useApp } from '../context/AppContext';

const Navbar = () => {
  const { loading } = useApp();

  return (
    <AppBar position="static">
      <Container maxWidth="lg">
        <Toolbar>
          <Typography
            variant="h6"
            component="div"
            sx={{ flexGrow: 1 }}
          >
            Mental Health Analyzer
          </Typography>
          
          <Link
            component={RouterLink}
            to="/"
            color="inherit"
            sx={{ textDecoration: 'none', marginRight: 2 }}
          >
            <Button color="inherit">Dashboard</Button>
          </Link>
          
          <Link
            component={RouterLink}
            to="/analysis"
            color="inherit"
            sx={{ textDecoration: 'none', marginRight: 2 }}
          >
            <Button
              color="inherit"
              disabled={loading}
            >
              New Analysis
            </Button>
          </Link>
        </Toolbar>
      </Container>
    </AppBar>
  );
};

export default Navbar;