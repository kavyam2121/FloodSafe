# FloodSafe – Flood Reporting and Management System
## Abstract
FloodSafe is a web-based application developed to report and manage flood emergencies. It allows users to submit flood reports by entering their name, mobile number, location, emergency type, and description.

The application is developed using HTML, CSS, Python, Flask, and SQLite. Flask handles backend operations, while SQLite stores the submitted flood report details. Users can submit reports, view all submitted reports, and delete individual reports. 

The main objective of this project is to provide a simple platform for collecting and managing flood-related information.
## Technologies Used
- HTML
- CSS
- Python
- Flask
- SQLite
## Features
- User-friendly homepage
- Flood emergency reporting form
- View all submitted flood reports
- Delete individual flood reports
- Store report details in SQLite database
## Project Structure
FloodSafe/
├── app.py
├── templates/
│   ├── index.html
│   ├── report.html
│   └── reports.html
├── static/
│   └── style.css
├── README.md
└── .gitignore
## How to Run the Project
1. Install Python.
2. Open the FloodSafe folder in VS Code.
3. Install Flask:
   `pip install flask`
4. Run the application:
   `python app.py`
5. Open the local Flask URL in your browser.

## Learning Outcomes
- Learned Python Flask basics.
- Understood frontend and backend integration.
- Practised SQLite database connectivity.
- Implemented basic CRUD operations.
