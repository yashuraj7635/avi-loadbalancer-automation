import yaml
from concurrent.futures import ThreadPoolExecutor

from core.auth import AuthClient
from core.api_client import APIClient
from core.prefetcher import PreFetcher
from tests.test_disable_vs import run_testcase


def main():
    # -------------------------------
    # 1. Load configuration from YAML
    # -------------------------------
    with open("config/config.yaml", "r") as f:
        config = yaml.safe_load(f)

    with open("config/testcases.yaml", "r") as f:
        testcases = yaml.safe_load(f)

    # -------------------------------
    # 2. Authentication (Register + Login)
    # -------------------------------
    auth_client = AuthClient(
        base_url=config["api"]["base_url"],
        username=config["credentials"]["username"],
        password=config["credentials"]["password"]
    )

    # Register user (safe if already exists)
    auth_client.register()

    # Login to get token
    token = auth_client.login()

    # -------------------------------
    # 3. Create API Client with Bearer Token
    # -------------------------------
    api_client = APIClient(
        base_url=config["api"]["base_url"],
        token=token
    )

    # -------------------------------
    # 4. Pre-Fetcher Stage
    # -------------------------------
    prefetcher = PreFetcher(api_client)
    virtual_services = prefetcher.fetch_all()

    # -------------------------------
    # 5. Execute Test Cases in Parallel
    # -------------------------------
    with ThreadPoolExecutor(max_workers=2) as executor:
        futures = []

        for testcase in testcases["testcases"]:
            futures.append(
                executor.submit(
                    run_testcase,
                    api_client,
                    virtual_services,
                    testcase
                )
            )

        # Wait for all test cases to complete
        for future in futures:
            future.result()


# Entry point
if __name__ == "__main__":
    main()
