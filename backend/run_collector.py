from app.collectors.redfish_client import RedfishClient
from app.collectors.telemetry import TelemetryCollector
from config.settings import REDFISH_HOST


def main():

    client = RedfishClient(REDFISH_HOST)

    print("\n=== Service Root ===")
    print(client.get("/redfish/v1"))

    print("\n=== Systems Collection ===")
    print(client.get_systems())

    print("\n=== System Details ===")
    print(client.get_system())

    print("\n=== Chassis Collection ===")
    print(client.get_chassis_collection())

    print("\n=== Chassis Details ===")
    print(client.get_chassis())

    print("\n=== Thermal ===")
    print(client.get_thermal())

    print("\n=== Power ===")
    print(client.get_power())

    print("\n=== Memory ===")
    print(client.get_memory())

    print("\n=== Processors ===")
    print(client.get_processors())

    print("\n=== Managers ===")
    print(client.get_managers())

    print("\n=== Log Services ===")
    print(client.get_log_services())

    print("\n=== Telemetry Data ===")

    collector = TelemetryCollector()

    data = collector.collect()

    print(data)


if __name__ == "__main__":
    main()