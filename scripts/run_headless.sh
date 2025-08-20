#!/bin/bash
source venv/bin/activate
locust -f locustfile.py --headless --load-shape common.shapes.CustomLoadShape --host=$(python -c "from common.config import HOST; print(HOST)")