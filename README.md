# 🔐 Login Brute-Force Detection System

A beginner-friendly Python Flask application that demonstrates cybersecurity concepts by implementing brute force attack detection and prevention mechanisms.

## 📋 Project Overview

This system simulates a secure login page with built-in protection against brute force attacks. It tracks login attempts, blocks suspicious IPs, and provides an admin interface to monitor security events.

### 🎯 Key Features

- **Flask Web Application**: Simple login interface
- **Brute Force Protection**: Blocks IPs after 5 failed attempts in 2 minutes
- **SQLite Database**: Stores login attempts and blocked IPs
- **Admin Dashboard**: Real-time monitoring of security events
- **Automatic IP Blocking**: 10-minute blocks for suspicious activity
- **Clean Architecture**: Modular code structure for easy understanding

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Browser   │───▶│  Flask App      │───▶│  Security Mgr   │
│                 │    │  (app.py)       │    │  (security.py)  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │                        │
                                ▼                        ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │   Templates     │    │   Database      │
                       │   (HTML/CSS)    │    │   (SQLite)      │
                       └─────────────────┘    └─────────────────┘
```

## 📁 Project Structure

```
Login - Brute force/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── app/
│   ├── database.py       # Database operations
│   └── security.py       # Security logic
├── templates/
│   ├── login.html        # Login page
│   ├── dashboard.html    # User dashboard
│   └── admin.html        # Admin panel
├── static/
│   └── css/
│       └── style.css     # Styling
├── tests/
│   └── test_brute_force.py # Test script
└── logs/                 # Log files (auto-created)
```

## 🚀 How to Run

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation Steps

1. **Clone/Download the project**
   ```bash
   cd "Login - Brute force"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   - Main login: http://localhost:5000
   - Admin panel: http://localhost:5000/admin?key=admin123

## 🧪 Testing the System

### Demo Credentials
- **admin** : password123
- **user** : user123  
- **demo** : demo123

### Manual Testing
1. Try logging in with correct credentials
2. Try wrong passwords 5+ times to trigger blocking
3. Check admin panel to see blocked IPs and logs

### Automated Testing
```bash
python tests/test_brute_force.py
```

## 📊 Modules Explanation

### 1. `app.py` - Main Application
- Flask routes for login, dashboard, admin
- Session management
- Request handling

### 2. `app/database.py` - Database Layer
- SQLite operations
- Login attempt logging
- IP blocking management
- Data retrieval for admin panel

### 3. `app/security.py` - Security Manager
- Brute force detection logic
- Authentication handling
- Security statistics

### 4. Templates - User Interface
- **login.html**: Login form with demo info
- **dashboard.html**: Success page after login
- **admin.html**: Security monitoring interface

## 🔒 Security Features

| Feature | Implementation |
|---------|----------------|
| **Rate Limiting** | Max 5 attempts per IP in 2 minutes |
| **IP Blocking** | 10-minute automatic blocks |
| **Attempt Logging** | All attempts stored with timestamps |
| **Admin Monitoring** | Real-time security dashboard |
| **Session Management** | Secure user sessions |

## 📈 Resume Description

**Login Brute-Force Detection System** - Developed a cybersecurity-focused web application using Python Flask that implements real-time brute force attack detection and prevention. Features include automated IP blocking after failed login attempts, SQLite database logging, admin monitoring dashboard, and comprehensive security analytics. Demonstrates understanding of web security principles, database design, and threat mitigation strategies.

## 🛠️ Customization Options

- **Modify thresholds**: Change max attempts, time windows in `security.py`
- **Add more users**: Update authentication logic
- **Enhanced logging**: Add more detailed logs
- **Email alerts**: Integrate email notifications for blocks
- **Database upgrade**: Switch from SQLite to PostgreSQL/MySQL

## 🚨 Important Notes

- This is a **demonstration project** for educational purposes
- Use strong authentication in production environments
- Consider additional security measures (HTTPS, CSRF protection, etc.)
- The admin key (`admin123`) should be changed in production

## 📚 Learning Outcomes

- Web application security concepts
- Brute force attack prevention
- Database design and operations
- Flask web framework
- HTML/CSS frontend development
- Python programming best practices

---

**Created for educational purposes - Cybersecurity Project Demo**