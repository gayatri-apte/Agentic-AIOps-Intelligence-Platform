import api from "./metrics";

export const getReportSummary = async ({
  hours = 24,
} = {}) => {
  const response = await api.get(
    "/reports/summary",
    {
      params: {
        hours,
      },
    }
  );

  return response.data;
};