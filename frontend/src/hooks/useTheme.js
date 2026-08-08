import {
    useEffect,
    useState,
  } from "react";
  
  const THEME_STORAGE_KEY = "aiops-theme";
  
  const getInitialTheme = () => {
    const savedTheme = localStorage.getItem(
      THEME_STORAGE_KEY
    );
  
    if (
      savedTheme === "dark" ||
      savedTheme === "light"
    ) {
      return savedTheme;
    }
  
    const prefersDark = window.matchMedia(
      "(prefers-color-scheme: dark)"
    ).matches;
  
    return prefersDark ? "dark" : "light";
  };
  
  function useTheme() {
    const [theme, setTheme] = useState(
      getInitialTheme
    );
  
    useEffect(() => {
      document.documentElement.setAttribute(
        "data-theme",
        theme
      );
  
      localStorage.setItem(
        THEME_STORAGE_KEY,
        theme
      );
    }, [theme]);
  
    const toggleTheme = () => {
      setTheme((currentTheme) =>
        currentTheme === "dark"
          ? "light"
          : "dark"
      );
    };
  
    return {
      theme,
      toggleTheme,
    };
  }
  
  export default useTheme;