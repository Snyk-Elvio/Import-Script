#!/usr/bin/env python3
"""
Snyk Import Script

This script reads repository data from import.json and makes POST requests
to the Snyk API endpoint for importing repositories. If the response is not
201 (Created), it logs the error reason and repository name to log.txt.
"""

import json
import os
import requests
import sys
import time
from datetime import datetime
from typing import Dict, Any


def load_import_data(file_path: str) -> Dict[str, Any]:
    """Load the import data from JSON file."""
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {file_path}: {e}")
        sys.exit(1)


def make_snyk_request(org_id: str, integration_id: str,
                      target: Dict[str, str]) -> tuple[int, str]:
    """
    Make a POST request to the Snyk import API endpoint.

    Returns:
        tuple: (status_code, response_text)
    """
    # Get authentication token from environment variable
    snyk_token = os.getenv('SNYK_TOKEN')
    if not snyk_token:
        return -1, "SNYK_TOKEN environment variable is not set"

    url = (f"https://api.snyk.io/v1/org/{org_id}/"
           f"integrations/{integration_id}/import")

    # Prepare the request payload
    payload = {
        "target": {
            "owner": target["owner"],
            "name": target["name"],
            "branch": target["branch"]
        },
        "files": [
            {
                # Default file path as per API spec
                "path": "example/package.json"
            }
        ]
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "*/*",
        "Authorization": f"token {snyk_token}"
    }

    try:
        response = requests.post(url, json=payload, headers=headers,
                                 timeout=30)
        return response.status_code, response.text
    except requests.exceptions.RequestException as e:
        return -1, f"Request failed: {str(e)}"


def log_error(repository_name: str, status_code: int, error_message: str):
    """Log error information to log.txt file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(f"[{timestamp}] Repository: {repository_name}\n")
        log_file.write(f"Status Code: {status_code}\n")
        log_file.write(f"Error: {error_message}\n")
        log_file.write("-" * 50 + "\n")


def main():
    """Main function to process all repositories from import.json."""
    # Check if SNYK_TOKEN is set
    if not os.getenv('SNYK_TOKEN'):
        print("Error: SNYK_TOKEN environment variable is not set.")
        print("Please set your Snyk API token:")
        print("export SNYK_TOKEN=your_token_here")
        sys.exit(1)

    import_file = "/Users/elvio/IMPORT DATA/import.json"

    print("Loading import data...")
    data = load_import_data(import_file)

    if "targets" not in data:
        print("Error: 'targets' key not found in import.json")
        sys.exit(1)

    targets = data["targets"]
    total_targets = len(targets)

    print(f"Found {total_targets} repositories to process.")

    successful_imports = 0
    failed_imports = 0

    # Clear the log file at the start
    with open("log.txt", "w", encoding="utf-8") as log_file:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_file.write(f"Snyk Import Log - Started at {timestamp}\n")
        log_file.write("=" * 80 + "\n\n")

    for i, target_data in enumerate(targets, 1):
        org_id = target_data.get("orgId")
        integration_id = target_data.get("integrationId")
        target = target_data.get("target", {})

        if not all([org_id, integration_id, target]):
            print(f"Skipping entry {i}: Missing required fields")
            continue

        repository_name = f"{target['owner']}/{target['name']}"
        print(f"Processing {i}/{total_targets}: {repository_name}")

        status_code, response_text = make_snyk_request(org_id,
                                                       integration_id,
                                                       target)

        if status_code == 201:
            print(f"✓ Successfully imported: {repository_name}")
            successful_imports += 1
        else:
            print(f"✗ Failed to import: {repository_name} "
                  f"(Status: {status_code})")
            log_error(repository_name, status_code, response_text)
            failed_imports += 1

        # Sleep for 0.3 seconds between requests to avoid overwhelming the API
        time.sleep(0.3)

    # Summary
    print("\n" + "=" * 50)
    print("Import Summary:")
    print(f"Total repositories: {total_targets}")
    print(f"Successful imports: {successful_imports}")
    print(f"Failed imports: {failed_imports}")

    if failed_imports > 0:
        print("\nError details have been logged to log.txt")

    print("Import process completed.")


if __name__ == "__main__":
    main()