import requests #Redfish is a REST API that communicates over HTTP/HTTPS.Eg to call http://localhost:8000/redfish/v1

class RedfishClient:
    def __init__(self, host): #constructor, runs automatically when object is created.
        self.host = host
    def get(self, endpoint):  #method to fetch data from Redfish endpoint.
        url = f"{self.host}{endpoint}" #combines host and endpoint into complete URL

        response = requests.get(url) #sends http get request.

        response.raise_for_status() #checks whether the request was successful.
        return response.json() #converts JSON recieved into python dictionary.
    def get_systems(self):
        return self.get("/redfish/v1/Systems")

    def get_system(self):
        systems = self.get_systems()
        system_url = systems["Members"][0]["@odata.id"]

        return self.get(system_url)

    def get_chassis_collection(self):
        return self.get("/redfish/v1/Chassis")
    def get_chassis(self):
        chassis = self.get_chassis_collection()
        members = chassis["Members"]
        chassis_uri = members[0]["@odata.id"]
        return self.get(chassis_uri)
    def get_thermal(self):
        chassis = self.get_chassis()
        thermal_uri = chassis["Thermal"]["@odata.id"]
        return self.get(thermal_uri)
    def get_power(self):
        chassis = self.get_chassis()
        power_uri = chassis["Power"]["@odata.id"]
        return self.get(power_uri)
    def get_memory(self):
        system = self.get_system()
        memory_uri = system["Memory"]["@odata.id"]
        return self.get(memory_uri)
    def get_processors(self):
        system = self.get_system()
        processor_uri = system["Processors"]["@odata.id"]
        return self.get(processor_uri)
    def get_managers(self):
        return self.get("/redfish/v1/Managers")
    def get_log_services(self):
        system = self.get_system()
        log_uri = system["LogServices"]["@odata.id"]
        return self.get(log_uri)
