from tests.step_executor import execute_steps


def run_testcase(api_client, virtual_services, testcase):
    """
    Run a single test case
    """

    target_vs_name = testcase["target_vs_name"]
    steps = testcase["steps"]

    target_vs = None

    for vs in virtual_services:
        if vs.get("name") == target_vs_name:
            target_vs = vs
            break

    if not target_vs:
        raise Exception(f"Target Virtual Service '{target_vs_name}' not found")

    uuid = target_vs["uuid"]

    execute_steps(api_client, steps, uuid)
