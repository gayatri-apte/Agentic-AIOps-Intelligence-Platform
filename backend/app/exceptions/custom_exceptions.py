class MetricNotFoundException(Exception):

    def __init__(self, metric_id=None):

        self.metric_id = metric_id