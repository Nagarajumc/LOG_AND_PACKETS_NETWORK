#!/bin/bash
echo "This script runs services locally without Docker (for quick testing)."
echo "You should create virtualenvs and install the requirements for each service, then run python app.py or generator.py."
echo "Example:"
echo "  python3 -m venv venv && source venv/bin/activate && pip install -r capture_service/requirements.txt && python capture_service/app.py"
