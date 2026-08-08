import api from "./metrics";


export const getActiveAnomalies =
async ({
  limit = 100,
} = {}) => {

  const response =
    await api.get(
      "/anomalies/active",
      {
        params: {
          limit,
        },
      }
    );

  return response.data;
};


export const getAnomalyHistory =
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
      "/anomalies",
      {
        params,
      }
    );

  return response.data;
};


export const resolveAnomaly =
async (anomalyId) => {

  const response =
    await api.patch(
      `/anomalies/${anomalyId}/resolve`
    );

  return response.data;
};