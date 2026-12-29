Local AI Powered CRUD API
A backend application built using FastAPI, SQLite, SQLAlchemy and Ollama. It provides Student CRUD operations and local AI question-answering with persistent conversation history.
Features

Create, Read, Update and Delete student records.
SQLite database integration.
Local AI integration using Ollama and Llama 3.2 (1B).
AI question and answer history storage.
Interactive API documentation using Swagger UI.
Linux systemd service management.
Automatic service restart configuration.

Technologies Used

Python
FastAPI
SQLite
SQLAlchemy
Ollama
Llama 3.2 (1B)
HTTPX
Linux systemd

API Endpoints



Method
Endpoint
Description




GET
/
Home


GET
/health
Health check


POST
/students/
Create student


GET
/students/
Get all students


PUT
/students/{student_id}
Update student


DELETE
/students/{student_id}
Delete student


POST
/ai/ask
Ask local AI


GET
/ai/history
View AI history



Installation

Clone the repository:

git clone https://github.com/muthu6369/Local-AI-CRUD-API.git
cd Local-AI-CRUD-API


Create and activate virtual environment:

python3 -m venv venv
source venv/bin/activate


Install dependencies:

python -m pip install -r requirements.txt


Install Ollama and download the model:

ollama pull llama3.2:1b


Initialize database:

python init_db.py


Start the API:

fastapi dev main.py --host 0.0.0.0


Open Swagger documentation:

http://localhost:8000/docs
Local AI Integration
The application connects to the locally running Ollama service and uses the Llama 3.2 1B model to generate answers. Questions and generated answers are stored in the SQLite database.
Systemd Service
The API is configured as a Linux systemd service with automatic restart enabled.
Check service status:
sudo systemctl status local-ai-crud-api

View logs:
sudo journalctl -u local-ai-crud-api -n 20 --no-pager

Author
Muthu Maheswari
GitHub: https://github.com/muthu6369

## Project Documentation

[View Swagger UI Documentation (PDF)](screenshots/Local%20AI%20Powered%20CRUD%20API%20-%20Swagger%20UI.pdf)

