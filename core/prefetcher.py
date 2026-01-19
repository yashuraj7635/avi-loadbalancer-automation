from utils.mock_connectors import mock_ssh, mock_rdp


class PreFetcher:
    def __init__(self, api_client):
        self.api = api_client

    def fetch_all(self):
        """
        Pre-Fetch stage:
        Fetch tenants, virtual services, and service engines
        """

        mock_ssh()
        mock_rdp()

        tenants_resp = self.api.get("/api/tenant")
        vs_resp = self.api.get("/api/virtualservice")
        se_resp = self.api.get("/api/serviceengine")

        tenants = tenants_resp.get("results", tenants_resp)
        virtual_services = vs_resp.get("results", vs_resp)
        service_engines = se_resp.get("results", se_resp)

        print(f"Tenants count: {len(tenants)}")
        print(f"Virtual Services count: {len(virtual_services)}")
        print(f"Service Engines count: {len(service_engines)}")

        # IMPORTANT: return LIST of virtual services
        return virtual_services
