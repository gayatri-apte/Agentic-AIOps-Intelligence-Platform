import {
    BrowserRouter,
    Navigate,
    Route,
    Routes,
  } from "react-router-dom";
  
  import AppLayout from "./layouts/AppLayout";
  
  import Dashboard from "./pages/Dashboard";
  import AlertsPage from "./pages/AlertsPage";
  import ReportsPage from "./pages/ReportsPage";
  
  function App() {
    return (
      <BrowserRouter>
        <Routes>
          <Route element={<AppLayout />}>
            <Route
              path="/"
              element={<Dashboard />}
            />
  
            <Route
              path="/alerts"
              element={<AlertsPage />}
            />
  
            <Route
              path="/reports"
              element={<ReportsPage />}
            />
  
            <Route
              path="*"
              element={<Navigate to="/" replace />}
            />
          </Route>
        </Routes>
      </BrowserRouter>
    );
  }
  
  export default App;