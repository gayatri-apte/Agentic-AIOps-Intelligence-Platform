import { Outlet } from "react-router-dom";

import Header from "../components/Header";
import useTheme from "../hooks/useTheme";

function AppLayout() {
  const {
    theme,
    toggleTheme,
  } = useTheme();

  return (
    <div className="dashboard-page">
      <Header
        theme={theme}
        onThemeToggle={toggleTheme}
      />

      <Outlet />
    </div>
  );
}

export default AppLayout;