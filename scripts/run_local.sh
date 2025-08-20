#!/bin/bash
source venv/bin/activate
locust -f locustfile.py --host=$(python -c "from common.config import HOST; print(HOST)")