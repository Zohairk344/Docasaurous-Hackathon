import React from 'react';

export default function LoginButton(): JSX.Element {
  const handleLogin = () => {
    // Redirect to better-auth.com for login/signup
    // In a real scenario, you would construct the URL with client ID, redirect URI, etc.
    window.location.href = 'https://better-auth.com/login?redirect_uri=' + window.location.origin;
  };

  return (
    <button className="button button--secondary navbar__item" onClick={handleLogin}>
      Login/Signup
    </button>
  );
}