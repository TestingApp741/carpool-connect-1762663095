import React, { useEffect, useState } from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import { ThemeProvider, createGlobalStyle } from 'styled-components';
import { AuthProvider } from './context/AuthContext';
import Home from './components/Home';
import Login from './components/Login';
import Register from './components/Register';
import RideRequests from './components/RideRequests';
import RideOffers from './components/RideOffers';
import NotFound from './components/NotFound';
import { fetchUserData } from './services/api';

const GlobalStyle = createGlobalStyle`
  body {
    margin: 0;
    font-family: 'Arial', sans-serif;
    background-color: #f4f4f4;
    color: #333;
    line-height: 1.6;
  }
  a {
    text-decoration: none;
    color: #007bff;
    transition: color 0.3s ease;
  }
  a:hover {
    color: #0056b3;
  }
`;

const theme = {
  colors: {
    primary: '#007bff',
    secondary: '#6c757d',
    background: '#f4f4f4',
    text: '#333',
    border: '#ccc',
  },
  borderRadius: '8px',
  spacing: '16px',
};

const App = () => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadUserData = async () => {
      try {
        const userData = await fetchUserData();
        setUser(userData);
      } catch (error) {
        console.error('Error fetching user data:', error);
      } finally {
        setLoading(false);
      }
    };

    loadUserData();
  }, []);

  if (loading) {
    return <div>Loading...</div>;
  }

  return (
    <ThemeProvider theme={theme}>
      <GlobalStyle />
      <AuthProvider value={{ user, setUser }}>
        <Router>
          <Switch>
            <Route path="/" exact component={Home} />
            <Route path="/login" component={Login} />
            <Route path="/register" component={Register} />
            <Route path="/ride-requests" component={RideRequests} />
            <Route path="/ride-offers" component={RideOffers} />
            <Route component={NotFound} />
          </Switch>
        </Router>
      </AuthProvider>
    </ThemeProvider>
  );
};

export default App;