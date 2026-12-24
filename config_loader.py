
# ==========================================================
# SECTION H: CONFIGURABLE PIPELINE
# Purpose: Read pipeline settings from a JSON file
# ==========================================================

import json
from pathlib import Path

# Find the project directory
BASE_FOLDER = Path(__file__).parent

# Locate the JSON configuration file
CONFIG_FILE = BASE_FOLDER / "config" / "pipeline_config.json"

# Read JSON configuration
with open(CONFIG_FILE, "r") as file:
    config = json.load(file)

# Display the configuration details
print("\n===== SECTION H: PIPELINE CONFIGURATION =====")

print("Project Name:", config["project_name"])

print("\nDatabase Settings:")
print("Host:", config["database"]["host"])
print("User:", config["database"]["user"])
print("Database:", config["database"]["database"])

print("\nPipeline Settings:")
print("Batch Size:", config["settings"]["batch_size"])
print("Allow Duplicates:", config["settings"]["allow_duplicates"])
print("Validation Enabled:", config["settings"]["enable_validation"])

print("\nJSON configuration loaded successfully!")
