# Court Data Fetcher

This is a simple Flask web app built to fulfill **Task 1** of the internship assignment.

It allows users to:
- Upload court case data (via a CSV file).
- Select a case type and case number.
- Fetch and display matching case details.

## 🔧 Technologies Used
- Python
- Flask
- HTML (Jinja templates)
- Docker

## 🐳 How to Run with Docker

1. Build the Docker image:
   ```bash
   docker build -t court-app .
