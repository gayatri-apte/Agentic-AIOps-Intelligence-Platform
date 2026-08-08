import { NavLink } from "react-router-dom";

import ThemeToggle from "./ThemeToggle";

function Header({
  theme,
  onThemeToggle,
}) {
  return (
    <header className="app-header">
      <div className="app-header-content">
        <div className="app-brand">
          <div className="app-brand-logo">
            AI
          </div>

          <div>
            <h1>Agentic AIOps</h1>
            <p>Infrastructure Intelligence</p>
          </div>
        </div>

        <nav className="app-navigation">
          <NavLink
            to="/"
            end
            className={({ isActive }) =>
              isActive
                ? "navigation-item navigation-item-active"
                : "navigation-item"
            }
          >
            Dashboard
          </NavLink>

          <NavLink
            to="/alerts"
            className={({ isActive }) =>
              isActive
                ? "navigation-item navigation-item-active"
                : "navigation-item"
            }
          >
            Alerts
          </NavLink>

          <NavLink
            to="/reports"
            className={({ isActive }) =>
              isActive
                ? "navigation-item navigation-item-active"
                : "navigation-item"
            }
          >
            Reports
          </NavLink>
        </nav>

        <ThemeToggle
          theme={theme}
          onToggle={onThemeToggle}
        />
      </div>
    </header>
  );
}

export default Header;