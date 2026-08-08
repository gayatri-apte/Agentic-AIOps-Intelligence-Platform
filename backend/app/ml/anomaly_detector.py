import numpy as np

from sklearn.ensemble import (
    IsolationForest,
)

from sklearn.preprocessing import (
    StandardScaler,
)

from app.services.anomaly_data_service import (
    FEATURE_COLUMNS,
)


class IsolationForestDetector:

    def __init__(
        self,
        contamination: float = 0.05,
        random_state: int = 42,
    ):
        self.contamination = (
            contamination
        )

        self.random_state = (
            random_state
        )

        self.scaler = StandardScaler()

        self.model = IsolationForest(
            contamination=contamination,
            random_state=random_state,
            n_estimators=150,
        )

    def detect(
        self,
        dataframe,
    ) -> dict:

        if dataframe is None:
            return self._empty_result(
                "No telemetry data available"
            )

        if len(dataframe) < 20:
            return self._empty_result(
                "At least 20 records are required"
            )

        features = dataframe[
            FEATURE_COLUMNS
        ].to_numpy()

        scaled_features = (
            self.scaler.fit_transform(
                features
            )
        )

        self.model.fit(
            scaled_features
        )

        current_sample = (
            scaled_features[-1:]
        )

        prediction = int(
            self.model.predict(
                current_sample
            )[0]
        )

        decision_score = float(
            self.model.decision_function(
                current_sample
            )[0]
        )

        is_anomaly = (
            prediction == -1
        )

        # decision_function is positive for
        # typical samples and negative for
        # abnormal samples.
        #
        # Convert it into a convenient
        # 0-1 abnormality score.
        abnormality = max(
            0.0,
            -decision_score,
        )

        anomaly_score = (
            1.0 -
            np.exp(
                -5.0 * abnormality
            )
        )

        return {
            "is_anomaly":
                bool(is_anomaly),

            "anomaly_score":
                round(
                    float(anomaly_score),
                    4,
                ),

            "raw_decision_score":
                round(
                    decision_score,
                    6,
                ),

            "message":
                (
                    "Isolation Forest detected "
                    "an unusual telemetry pattern."
                    if is_anomaly
                    else
                    "Telemetry pattern appears normal."
                ),
        }

    @staticmethod
    def _empty_result(
        message,
    ):
        return {
            "is_anomaly": False,
            "anomaly_score": 0.0,
            "raw_decision_score": 0.0,
            "message": message,
        }