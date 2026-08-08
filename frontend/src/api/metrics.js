import axios from "axios";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8001";

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    "Content-Type": "application/json",
  },
});

export const getLatestMetric = async () => {
  try {
    const response = await api.get("/metrics/latest");
    return response.data;
  } catch (error) {
    console.error("Failed to fetch latest metric:", error);
    throw new Error(
      error.response?.data?.detail || "Unable to fetch latest metric."
    );
  }
};

export const getMetricHistory = async ({
  limit = 50,
  offset = 0,
  serverName = null,
} = {}) => {
  try {
    const params = {
      limit,
      offset,
    };

    if (serverName) {
      params.server_name = serverName;
    }

    const response = await api.get("/metrics/history", {
      params,
    });

    return response.data;
  } catch (error) {
    console.error("Failed to fetch metric history:", error);
    throw new Error(
      error.response?.data?.detail || "Unable to fetch metric history."
    );
  }
};

export default api;