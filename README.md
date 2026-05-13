# Vista Analytics — Layoff & Job Market Analytics Platform

A web-based analytics dashboard built using Flask and MySQL to analyze global layoff trends, industry insights, and job market data through interactive charts and reports.

---

# Features

* User Authentication (Login & Signup)
* Secure Password Hashing using bcrypt
* Interactive Dashboard
* Layoff Analytics Visualization
* Industry Wise Layoff Analysis
* Job Market Insights
* Reports & Insights Module
* CSV Report Download
* Search & Filter Functionality
* Responsive UI using Bootstrap
* Chart Visualizations using Chart.js
* Session Management
* Dynamic Data Rendering with Flask & Jinja2

---

# Tech Stack

## Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript
* Chart.js

## Backend

* Python
* Flask

## Database

* MySQL

## Additional Tools

* bcrypt
* python-dotenv
* gunicorn

---

# Project Structure

```bash
vista-analytics/
│
├── static/
│   └── css/
│
├── templates/
│
├── datasets/
│
├── database/
│
├── services/
│
├── screenshots/
│   ├── signup-page.png
│   ├── login-page.png
│   ├── dashboard-overview.png
│   ├── layoff-analytics.png
│   ├── job-market-insights.png
│   └── reports-dashboard.png
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── database.sql
```

---

# Installation & Setup

## 1. Clone Repository

```bash
git clone https://github.com/shersinghcodes/vista-analytics.git
```

---

## 2. Open Project Folder

```bash
cd vista-analytics
```

---

## 3. Create Virtual Environment

```bash
python -m venv venv
```

---

## 4. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 6. Configure Environment Variables

Create a `.env` file and add:

```env
SECRET_KEY=your_secret_key
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=your_database_name
```

---

## 7. Run Application

```bash
python app.py
```

---

# Modules

## Authentication Module

Handles user registration, login, logout, and session management.

## Dashboard Module

Displays analytics cards, charts, and key insights related to layoffs and industries.

## Layoff Analytics Module

Provides detailed industry-wise and year-wise layoff analysis.

## Job Market Insights Module

Displays trends and insights related to the job market and layoffs.

## Reports Module

Generates reports and allows CSV data download.

---

# Key Functionalities

* Dynamic chart rendering
* Industry-based analysis
* Year-wise layoff trends
* Secure authentication system
* Data visualization dashboard
* Report generation and export

---

# Future Scope

* Advanced filtering & search
* Cloud database integration
* Improved dashboard visualizations
* Real-time dataset updates
* Role-based authentication system
* Enhanced analytics reporting

---

# Project Screenshots

## Signup Page

Displays user registration form with full name, email, and password fields.

![Signup Page](screenshots/signup-page.png)

---

## Login Page

Secure login interface with session-based authentication and bcrypt password validation.

![Login Page](screenshots/login-page.png)

---

## Dashboard Overview

Main analytics dashboard featuring KPI cards, charts, filters, and company layoff statistics.

![Dashboard Overview](screenshots/dashboard-overview.png)

---

## Layoff Analytics

Industry-wise and year-wise layoff analysis using interactive charts and visualization.

![Layoff Analytics](screenshots/layoff-analytics.png)

---

## Job Market Insights

Displays job market trends, sector-wise insights, and analytics summaries.

![Job Market Insights](screenshots/job-market-insights.png)

---

## Reports Dashboard

Reports module with CSV export functionality, analytics summaries, and reports table.

![Reports Dashboard](screenshots/reports-dashboard.png)

---

# Author

**Sher Singh Rao**

* GitHub: https://github.com/shersinghcodes
* LinkedIn: https://www.linkedin.com/in/sher-singh-rao-82a9b2283

---

# License

This project is developed for educational and portfolio purposes.
