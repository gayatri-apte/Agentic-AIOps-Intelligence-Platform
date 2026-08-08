import api from "./metrics";


export const getActiveInsights =
async ({
  limit = 100,
} = {}) => {

  const response =
    await api.get(
      "/insights/active",
      {
        params: {
          limit,
        },
      }
    );

  return response.data;
};


export const getInsightHistory =
async ({
  limit = 100,
  offset = 0,
  resolved = null,
} = {}) => {

  const params = {
    limit,
    offset,
  };

  if (resolved !== null) {

    params.resolved =
      resolved;

  }

  const response =
    await api.get(
      "/insights",
      {
        params,
      }
    );

  return response.data;
};


export const getLatestInsight =
async () => {

  const response =
    await api.get(
      "/insights/latest"
    );

  return response.data;
};


export const resolveInsight =
async (insightId) => {

  const response =
    await api.patch(
      `/insights/${insightId}/resolve`
    );

  return response.data;
};