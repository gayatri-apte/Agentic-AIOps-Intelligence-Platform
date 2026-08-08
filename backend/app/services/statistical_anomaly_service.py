import numpy as np

from app.services.anomaly_data_service import (
    FEATURE_COLUMNS,
)


class StatisticalAnomalyService:

    Z_SCORE_THRESHOLD = 3.0

    @staticmethod
    def analyze(
        dataframe,
    ) -> dict:

        if dataframe is None:
            return {
                "is_anomaly": False,
                "score": 0.0,
                "reasons": [],
            }

        if len(dataframe) < 10:
            return {
                "is_anomaly": False,
                "score": 0.0,
                "reasons": [
                    "Not enough historical data"
                ],
            }

        history = dataframe.iloc[:-1]
        current = dataframe.iloc[-1]

        reasons = []
        abnormal_scores = []

        for column in FEATURE_COLUMNS:

            mean = history[column].mean()
            std = history[column].std()

            if (
                std is None
                or np.isnan(std)
                or std == 0
            ):
                continue

            value = current[column]

            z_score = abs(
                (value - mean) / std
            )

            abnormal_scores.append(
                float(z_score)
            )

            if (
                z_score
                >= StatisticalAnomalyService
                .Z_SCORE_THRESHOLD
            ):
                reasons.append(
                    f"{column} deviated "
                    f"{z_score:.2f} standard "
                    f"deviations from recent behavior"
                )

        if not abnormal_scores:
            return {
                "is_anomaly": False,
                "score": 0.0,
                "reasons": [],
            }

        maximum_z = max(
            abnormal_scores
        )

        score = min(
            maximum_z / 5.0,
            1.0,
        )

        return {
            "is_anomaly":
                len(reasons) > 0,

            "score":
                round(score, 4),

            "reasons":
                reasons,
        }