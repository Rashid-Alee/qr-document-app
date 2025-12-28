#!/usr/bin/env bash
# build.sh - Render build script

# Install Python dependencies
pip install -r requirements.txt

# Create necessary directories
mkdir -p uploads
mkdir -p database
