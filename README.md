VMware Avi Load Balancer – Python Test Automation Framework
Overview

This project implements a Python-based, configuration-driven test automation framework to interact with a mock VMware Avi Load Balancer REST API.
The framework is designed to demonstrate foundational knowledge of Avi concepts, REST API automation, parallel execution, and clean modular design.

The framework follows the complete execution workflow defined in the assignment and is suitable for technical interview discussion.

Objectives

Automate REST API interactions with a mock Avi Controller

Use YAML-based configuration for endpoints, credentials, and test cases

Support parallel execution of test cases

Follow a structured test execution lifecycle

Demonstrate extensibility with mock SSH and RDP components

Technologies Used

Python 3

requests – REST API communication

PyYAML – YAML configuration parsing

ThreadPoolExecutor – Parallel execution

Project Structure
avi-test-framework/
│
├── config/
│   ├── config.yaml          # API base URL & credentials
│   ├── testcases.yaml       # Test case definitions (YAML-driven)
│
├── core/
│   ├── auth.py              # Register & login (POST APIs)
│   ├── api_client.py        # Generic GET / PUT API client
│   ├── prefetcher.py        # Pre-fetcher execution stage
│
├── tests/
│   ├── step_executor.py     # YAML step execution engine
│   ├── test_disable_vs.py   # Test case logic
│
├── utils/
│   ├── mock_connectors.py   # Mock SSH & RDP methods
│
├── main.py                  # Framework entry point
├── requirements.txt         # Python dependencies
└── README.md

Configuration Files
config/config.yaml

Stores environment-level configuration.

api:
  base_url: https://semantic-brandea-banao-dc049ed0.koyeb.app

credentials:
  username: Yashu_123
  password: Yashu@7635
config/testcases.yaml

Defines test cases and API actions dynamically.

testcases:
  - name: disable_backend_vs
    target_vs_name: backend-vs-t1r_1000-1

    steps:
      - method: GET
        endpoint: /api/virtualservice/{uuid}
        validate:
          enabled: true

      - method: PUT
        endpoint: /api/virtualservice/{uuid}
        payload:
          enabled: false

      - method: GET
        endpoint: /api/virtualservice/{uuid}
        validate:
          enabled: false

Execution Workflow

The framework follows the four-stage execution model:

1. Pre-Fetcher

Fetches all Tenants, Virtual Services, and Service Engines

Logs the count of each resource

Executes mock SSH and RDP checks

2. Pre-Validation

Identifies the Virtual Service by name (backend-vs-t1r_1000-1)

Validates that "enabled": true before proceeding

3. Task / Trigger

Sends a PUT request using the Virtual Service UUID

Payload: { "enabled": false }

Disables the target Virtual Service

4. Post-Validation

Performs a follow-up GET request

Confirms "enabled": false

Authentication Flow

POST /register – Registers a new user (safe if user already exists)

POST /login – Authenticates user and retrieves token

Bearer Token is used for all subsequent API calls

Mock Components

The framework includes stubbed automation components:

MOCK_SSH: Connecting to host...
MOCK_RDP: Validating remote connection...


These demonstrate framework extensibility without requiring real remote connections.

Parallel Execution

Test cases are executed in parallel using ThreadPoolExecutor

Ensures faster execution and simulates real-world automation scenarios

How to Run the Project
1. Install Dependencies
pip install -r requirements.txt

2. Update Credentials

Edit config/config.yaml with a unique username and password.

3. Run the Framework
python main.py

Sample Output
MOCK_SSH: Connecting to host avi-controller...
MOCK_RDP: Validating remote connection...
Tenants count: 2
Virtual Services count: 3
Service Engines count: 3
Executing GET /api/virtualservice/<uuid>
Executing PUT /api/virtualservice/<uuid>
Executing GET /api/virtualservice/<uuid>

Key Design Highlights

Fully YAML-driven automation

No hardcoded credentials or API endpoints

Clean separation of concerns

Interview-friendly, explainable architecture

Extensible for additional test cases and APIs

Interview Notes

This framework demonstrates:

Understanding of Avi Load Balancer concepts

REST API automation best practices

Configuration-driven test execution

Parallel processing

Defensive coding and API validation

Author

YASH RAJ
Candidate – Python Test Automation Framework Assignment