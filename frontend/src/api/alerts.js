import api from "./metrics";

export const getActiveAlerts = async ({
  limit = 100,
} = {}) => {
  const response = await api.get(
    "/alerts/active",
    {
      params: {
        limit,
      },
    }
  );

  return response.data;
};

export const getAlertHistory = async ({
  limit = 100,
  offset = 0,
  severity = null,
  acknowledged = null,
  resolved = null,
} = {}) => {
  const params = {
    limit,
    offset,
  };

  if (severity !== null) {
    params.severity = severity;
  }

  if (acknowledged !== null) {
    params.acknowledged = acknowledged;
  }

  if (resolved !== null) {
    params.resolved = resolved;
  }

  const response = await api.get(
    "/alerts",
    {
      params,
    }
  );

  return response.data;
};

export const acknowledgeAlert = async (
  alertId
) => {
  const response = await api.patch(
    `/alerts/${alertId}/acknowledge`
  );

  return response.data;
};

export const resolveAlert = async (
  alertId
) => {
  const response = await api.patch(
    `/alerts/${alertId}/resolve`
  );

  return response.data;
};