#!/bin/bash

# Script to run the Deloitte project with specific port

# Activate virtual environment
source ../venv_deloitte/bin/activate

# Set environment variables
export STREAMLIT_SERVER_PORT=8502
export STREAMLIT_SERVER_ADDRESS=localhost
export STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

# Run the app
echo "🚀 Starting Daikibo Telemetry Analysis on port 8502..."
echo "📊 Dashboard akan terbuka di browser secara otomatis"
echo "🔍 Pastikan Ollama sudah running untuk AI Assistant"

streamlit run ../src/app.py \
    --server.port 8502 \
    --server.address localhost \
    --browser.gatherUsageStats false \
    --theme.base light \
    --theme.primaryColor "#1E3A8A" \
    --theme.backgroundColor "#FFFFFF" \
    --theme.secondaryBackgroundColor "#F3F4F6"