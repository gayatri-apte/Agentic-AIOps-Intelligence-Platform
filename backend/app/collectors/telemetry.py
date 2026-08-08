from app.collectors.redfish_client import RedfishClient
from config.settings import REDFISH_HOST

class TelemetryCollector:

    def __init__(self):
        self.client = RedfishClient(REDFISH_HOST)

    def collect(self):

        system = self.client.get_system()
        thermal = self.client.get_thermal()
        power = self.client.get_power()

        metrics = {

            # System Information
            "server_name":
                system.get("Name"),

            "manufacturer":
                system.get("Manufacturer"),

            "model":
                system.get("Model"),

            "power_state":
                system.get("PowerState"),

            "health":
                system.get(
                    "Status",
                    {}
                ).get(
                    "Health"
                ),

            # CPU Information
            "cpu_count":
                system.get(
                    "ProcessorSummary",
                    {}
                ).get(
                    "Count"
                ),

            "logical_processors":
                system.get(
                    "ProcessorSummary",
                    {}
                ).get(
                    "LogicalProcessorCount"
                ),

            # Memory Information
            "memory_gb":
                system.get(
                    "MemorySummary",
                    {}
                ).get(
                    "TotalSystemMemoryGiB"
                ),

            # Temperature Metrics
            "cpu1_temp_c":
                thermal.get(
                    "Temperatures",
                    [{}]
                )[0].get(
                    "ReadingCelsius"
                ),

            "intake_temp_c":
                thermal.get(
                    "Temperatures",
                    [{}, {}, {}]
                )[2].get(
                    "ReadingCelsius"
                ),

            # Fan Metrics
            "fan1_rpm":
                thermal.get(
                    "Fans",
                    [{}]
                )[0].get(
                    "Reading"
                ),

            "fan2_rpm":
                thermal.get(
                    "Fans",
                    [{}, {}]
                )[1].get(
                    "Reading"
                ),

            # Power Metrics
            "power_consumed_watts":
                power.get(
                    "PowerControl",
                    [{}]
                )[0].get(
                    "PowerConsumedWatts"
                ),

            "power_allocated_watts":
                power.get(
                    "PowerControl",
                    [{}]
                )[0].get(
                    "PowerAllocatedWatts"
                ),

            "average_power_watts":
                power.get(
                    "PowerControl",
                    [{}]
                )[0].get(
                    "PowerMetrics",
                    {}
                ).get(
                    "AverageConsumedWatts"
                ),

            "max_power_watts":
                power.get(
                    "PowerControl",
                    [{}]
                )[0].get(
                    "PowerMetrics",
                    {}
                ).get(
                    "MaxConsumedWatts"
                ),

            "min_power_watts":
                power.get(
                    "PowerControl",
                    [{}]
                )[0].get(
                    "PowerMetrics",
                    {}
                ).get(
                    "MinConsumedWatts"
                )
        }

        return metrics