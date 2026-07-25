# Page Pulse

Page Pulse is a web-based website analyzer built with FastAPI. It analyzes a given website URL and provides useful information about the webpage.

## Features

- Analyze a website using its URL
- Simple and user-friendly web interface
- FastAPI backend
- HTML templates using Jinja2
- Static files support
- URL validation
- Automated unit testing with Pytest

## Technologies Used

- Python
- FastAPI
- Jinja2
- HTML/CSS
- Pytest
- Requests / HTTP client libraries

## Project Structure

```text
page_pulse/
│
├── main.py
├── parser.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   └── ...
│
└── tests/
    └── test_parser.py
