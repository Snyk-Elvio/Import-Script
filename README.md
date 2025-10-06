# Snyk Import Script

This Python script automates the import of repositories into Snyk by making API requests to the Snyk import endpoint. It processes repositories from a JSON configuration file and logs any failures to a log file.

## Features

- Reads repository data from `import.json`
- Makes authenticated POST requests to Snyk API
- Logs failed imports with detailed error information
- Includes rate limiting (0.3 second delay between requests)
- Provides progress tracking and summary statistics

## Prerequisites

1. **Python 3.7+** - Make sure you have Python installed
2. **Snyk API Token** - You'll need a valid Snyk API token
3. **Required Python packages**:
   - `requests` - For making HTTP requests

## Installation

Using Virtual Environment (Recommended)

1. **Create a virtual environment:**
   ```bash
   python -m venv snyk-import-env
   ```

2. **Activate the virtual environment:**
   
   **On Windows:**
   ```bash
   snyk-import-env\Scripts\activate
   ```
   
   **On macOS/Linux:**
   ```bash
   source snyk-import-env/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Deactivate the virtual environment when done:**
   ```bash
   deactivate
   ```

### Getting Started

1. Clone or download this script to your local machine
2. Navigate to the project directory
3. Follow the virtual environment setup above (recommended)

## Configuration

### 1. Set up your Snyk API Token

Set the `SNYK_TOKEN` environment variable with your Snyk API token:

```bash
export SNYK_TOKEN=your_snyk_api_token_here
```

To find your Snyk API token:
1. Log in to [Snyk.io](https://snyk.io)
2. Go to Account Settings → API Token
3. Copy your token

### 2. Prepare your import.json file

The script expects an `import.json` file with the following structure:

```json
{
  "targets": [
    {
      "orgId": "your-org-id",
      "integrationId": "your-integration-id",
      "target": {
        "owner": "organization-name",
        "name": "repository-name",
        "branch": "main"
      }
    }
  ]
}
```

## Usage

1. **Activate your virtual environment** (if using one):
   
   **On Windows:**
   ```bash
   snyk-import-env\Scripts\activate
   ```
   
   **On macOS/Linux:**
   ```bash
   source snyk-import-env/bin/activate
   ```

2. **Run the script** from the directory containing your `import.json` file:
   ```bash
   python snyk_import_script.py
   ```

3. **Deactivate the virtual environment** when finished:
   ```bash
   deactivate
   ```

## Output

### Console Output

The script provides real-time progress updates:

```
Loading import data...
Found 150 repositories to process.
Processing 1/150: Waystar/TechOps_DevOps_General
✓ Successfully imported: Waystar/TechOps_DevOps_General
Processing 2/150: Waystar/Claims_Service_CaringoSweeper
✗ Failed to import: Waystar/Claims_Service_CaringoSweeper (Status: 404)
...

==================================================
Import Summary:
Total repositories: 150
Successful imports: 145
Failed imports: 5

Error details have been logged to log.txt
Import process completed.
```

### Log File

Failed imports are logged to `log.txt` with detailed error information:

```
Snyk Import Log - Started at 2024-01-15 10:30:00
================================================================================

[2024-01-15 10:30:05] Repository: Waystar/Claims_Service_CaringoSweeper
Status Code: 404
Error: {"error": "Repository not found"}
--------------------------------------------------
[2024-01-15 10:30:08] Repository: Waystar/ARCHIVE_Remits_PaymentReconciliation
Status Code: 403
Error: {"error": "Access denied"}
--------------------------------------------------
```

## API Endpoint

The script makes POST requests to:
```
POST /v1/org/{orgId}/integrations/{integrationId}/import
```

With the following payload structure:
```json
{
  "target": {
    "owner": "organization-name",
    "name": "repository-name",
    "branch": "main"
  },
}
```

## Error Handling

The script handles various error scenarios:

- **Missing SNYK_TOKEN**: Script exits with clear instructions
- **Invalid JSON**: Reports JSON parsing errors
- **Network errors**: Captures and logs request failures
- **API errors**: Logs non-201 status codes with response details

## Rate Limiting

The script includes a 0.3-second delay between requests to avoid overwhelming the Snyk API. This helps prevent rate limiting issues.

## Troubleshooting

### Common Issues

1. **"SNYK_TOKEN environment variable is not set"**
   - Make sure you've exported your Snyk API token
   - Verify the token is valid and not expired

2. **"File import.json not found"**
   - Ensure `import.json` exists in the same directory as the script
   - Check the file path is correct

3. **"Invalid JSON in import.json"**
   - Validate your JSON file using an online JSON validator
   - Check for syntax errors like missing commas or brackets

4. **403 Forbidden errors**
   - Verify your API token has the necessary permissions
   - Check that you have access to the organization and integration IDs

5. **404 Not Found errors**
   - Verify the repository exists and is accessible
   - Check that the organization and integration IDs are correct

### Getting Help

If you encounter issues:

1. Check the `log.txt` file for detailed error messages
2. Verify your `import.json` structure matches the expected format
3. Ensure your Snyk API token has the necessary permissions
4. Contact your Snyk administrator if you need help with organization/integration IDs

## Security Notes

- Never commit your `SNYK_TOKEN` to version control
- Store your API token securely
- The script only logs error information, not sensitive data
- Consider using environment-specific tokens for different deployments

## License

This script is provided as-is for educational and operational purposes.
