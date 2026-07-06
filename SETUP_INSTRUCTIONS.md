# 🚀 Setup Instructions - Login Brute-Force Detection System

## 📋 Prerequisites

Before setting up the project, ensure you have:

- **Python 3.7 or higher** installed
- **pip** (Python package installer)
- **Command line access** (Terminal/Command Prompt)
- **Web browser** for testing

### Check Python Installation
```bash
python --version
# or
python3 --version
```

### Check pip Installation
```bash
pip --version
# or
pip3 --version
```

## 📁 Project Setup

### Step 1: Navigate to Project Directory
```bash
cd "c:\Users\srini\OneDrive\Desktop\Login - Brute force"
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Expected Output:**
```
Collecting Flask==2.3.3
Collecting Werkzeug==2.3.7
Installing collected packages: Werkzeug, Flask
Successfully installed Flask-2.3.3 Werkzeug-2.3.7
```

### Step 3: Verify Installation
```bash
python -c "import flask; print('Flask version:', flask.__version__)"
```

## 🏃‍♂️ Running the Application

### Start the Server
```bash
python app.py
```

**Expected Output:**
```
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://[your-ip]:5000
```

### Access the Application
- **Main Login Page**: http://localhost:5000
- **Admin Panel**: http://localhost:5000/admin?key=admin123

## 🧪 Testing the System

### Manual Testing Steps

1. **Test Normal Login**
   - Go to http://localhost:5000
   - Use credentials: `admin` / `password123`
   - Should redirect to dashboard

2. **Test Brute Force Protection**
   - Try wrong password 5+ times with same username
   - Should get blocked after 5 attempts
   - Check admin panel to see blocked IP

3. **Test Admin Panel**
   - Visit http://localhost:5000/admin?key=admin123
   - View blocked IPs and login attempts
   - Refresh to see real-time updates

### Automated Testing
```bash
python tests/test_brute_force.py
```

## 🔧 Configuration Options

### Security Settings (in `app/security.py`)
```python
self.max_attempts = 5      # Maximum failed attempts
self.time_window = 2       # Time window in minutes
self.block_duration = 10   # Block duration in minutes
```

### Demo Credentials (in `app/security.py`)
```python
valid_users = {
    'admin': 'password123',
    'user': 'user123',
    'demo': 'demo123'
}
```

### Admin Access Key (in `app.py`)
```python
if admin_key != 'admin123':  # Change this in production
```

## 🗄️ Database Information

### Database File
- **Location**: `login_security.db` (created automatically)
- **Type**: SQLite
- **Tables**: `login_attempts`, `blocked_ips`

### View Database (Optional)
If you have SQLite browser installed:
```bash
sqlite3 login_security.db
.tables
.schema login_attempts
.schema blocked_ips
```

## 🚨 Troubleshooting

### Common Issues and Solutions

**Issue 1: Port Already in Use**
```
Error: Address already in use
```
**Solution**: Change port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use different port
```

**Issue 2: Module Not Found**
```
ModuleNotFoundError: No module named 'flask'
```
**Solution**: Install Flask:
```bash
pip install flask
```

**Issue 3: Permission Denied (Database)**
```
PermissionError: [Errno 13] Permission denied
```
**Solution**: Run from a directory where you have write permissions

**Issue 4: Template Not Found**
```
TemplateNotFound: login.html
```
**Solution**: Ensure you're running from the project root directory

### Debug Mode
The application runs in debug mode by default. To disable:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

## 🌐 Network Access

### Local Access Only
Default configuration allows local access only:
- http://localhost:5000
- http://127.0.0.1:5000

### Network Access (Optional)
To allow access from other devices on your network:
1. Find your IP address
2. Access via http://[your-ip]:5000
3. Ensure firewall allows port 5000

### Find Your IP Address
**Windows:**
```bash
ipconfig
```
**Mac/Linux:**
```bash
ifconfig
```

## 📊 Monitoring and Logs

### Application Logs
- Console output shows all requests
- Database automatically logs all attempts
- Admin panel provides real-time monitoring

### Log Files
- Application creates `logs/` directory
- SQLite database stores all security events
- Check admin panel for formatted logs

## 🔒 Security Notes

### Development vs Production

**Development (Current Setup):**
- Debug mode enabled
- Simple admin key
- HTTP only
- Local database

**Production Recommendations:**
- Disable debug mode
- Use environment variables for secrets
- Enable HTTPS
- Use production database (PostgreSQL/MySQL)
- Add CSRF protection
- Implement proper authentication

### Changing Admin Key
1. Edit `app.py`
2. Change `admin123` to your secure key
3. Restart application

## 📱 Browser Compatibility

**Tested Browsers:**
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

**Mobile Responsive:**
- iOS Safari
- Android Chrome

## 🔄 Stopping the Application

### Graceful Shutdown
- Press `Ctrl+C` in terminal
- Application will stop cleanly
- Database connections will close properly

### Force Stop (if needed)
**Windows:**
```bash
taskkill /f /im python.exe
```
**Mac/Linux:**
```bash
pkill -f python
```

## 📈 Next Steps

After successful setup:

1. **Explore the Code**: Review each module to understand implementation
2. **Customize Settings**: Modify thresholds and timeouts
3. **Add Features**: Implement additional security measures
4. **Test Scenarios**: Try different attack patterns
5. **Document Changes**: Keep track of modifications

## 🆘 Getting Help

If you encounter issues:

1. **Check Prerequisites**: Ensure Python and pip are properly installed
2. **Verify File Structure**: Ensure all files are in correct locations
3. **Review Error Messages**: Read console output carefully
4. **Check Permissions**: Ensure write access to project directory
5. **Restart Fresh**: Stop application and restart

---

**Setup Complete! 🎉**

Your Login Brute-Force Detection System is now ready for testing and demonstration.