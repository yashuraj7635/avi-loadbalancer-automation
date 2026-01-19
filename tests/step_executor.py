def execute_steps(api_client, steps, uuid):
    """
    Executes steps defined in YAML dynamically
    """

    for step in steps:
        method = step["method"]
        endpoint = step["endpoint"].replace("{uuid}", uuid)

        print(f"Executing {method} {endpoint}")

        if method == "GET":
            response = api_client.get(endpoint)

        elif method == "PUT":
            payload = step.get("payload", {})
            response = api_client.put(endpoint, payload)

        else:
            raise Exception("Unsupported HTTP method")

        # Validation (if defined)
        if "validate" in step:
            for key, expected_value in step["validate"].items():
                actual_value = response.get(key)
                assert actual_value == expected_value, (
                    f"Validation failed for {key}: "
                    f"expected {expected_value}, got {actual_value}"
                )
