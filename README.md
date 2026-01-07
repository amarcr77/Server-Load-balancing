# Server Load Balancing System using Flask and Google Sheets

## 📌 Project Overview
This project implements a **server load balancing system** with a **Python Flask web application** that provides a **login interface** and uses **Google Spreadsheet as the backend database**.  
The system demonstrates how incoming user requests can be distributed across multiple servers while maintaining user authentication and logging data in a centralized, cloud-based backend.

The project is designed for **educational and academic purposes**, showcasing concepts such as:
- Load balancing
- Web authentication
- Cloud-based data storage
- Backend–frontend interaction

---

## ⚙️ Technologies Used
- **Python 3**
- **Flask** – Web framework
- **Google Sheets API** – Backend database
- **HTML / CSS** – Frontend UI
- **JavaScript** (optional) – Client-side validation
- **NGINX / Round Robin Logic** (simulated or configured) – Load balancing

---

## 🏗️ System Architecture
Client (Browser)
|
v
Load Balancer
|
v
Flask Web Servers (Multiple Instances)
|
v
Google Spreadsheet (Backend Database)
---

## 🏗️ Project_Structure
server-load-balancing/
│
├── app.py # Main Flask application
├──load_balancer.py
├── requirements.txt # Python dependencies
├── credentials.json # Google API credentials
├── templates/
│ └── login.html # Login page
│ └── dashboard.html # Login page
├── README.md # Project documentation

## Run Flask App
>>python app.py
