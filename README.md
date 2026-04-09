# Python Complaint Management System

A simple complaint management project built with Python, Flask, and Oracle Database.  
It allows users to create, view, update, and delete product complaints through a REST API, and also includes a basic AI-style complaint guidance helper.

## About

This project is designed as a beginner-friendly complaint management system for learning:

- Python backend development
- Flask API creation
- Oracle database connectivity
- CRUD operations
- Basic project structure using service classes and exception handling

It contains both:

- A Flask-based web API in `codes/app.py`
- A console dashboard in `codes/Dashboard.py`

## Features

- Add a new complaint
- View all complaints
- Update complaint status
- Delete a complaint
- Basic complaint help suggestion by product
- Oracle database integration
- Custom exception handling

## Project Structure

```text
PY_complaint/
├── codes/
│   ├── app.py
│   ├── Dashboard.py
│   ├── db.py
│   ├── ComplaintService.py
│   ├── ComplaintServiceImpl.py
│   └── ComplaintException.py
├── requirements.txt
└── README.md
```

## API Endpoints

- `GET /complaints` - Get all complaints
- `POST /complaint` - Create a new complaint
- `PUT /complaint/<id>` - Update complaint status
- `DELETE /complaint/<id>` - Delete a complaint
- `GET /ai-help/<product>` - Get complaint writing help for a product

## Example Complaint JSON

```json
{
  "name": "John",
  "product": "Mobile",
  "issue": "Battery issue"
}
```

## Requirements

- Python 3.x
- Flask
- Oracle Database
- `oracledb` Python package

## Run The Project

From the `codes` folder:

```powershell
python app.py
```

Then open:

```text
http://127.0.0.1:5000/complaints
```

## Notes

- The root URL `/` is not defined in the app, so opening only `127.0.0.1:5000` will show `404 Not Found`.
- Make sure Oracle Database is running and the `complaints` table exists before testing the API.

## Tags

`python` `flask` `oracle` `database` `crud` `rest-api` `complaint-management` `backend` `beginner-project`

## Author

Project created for learning and practice with Python, Flask, and database-driven application development.
