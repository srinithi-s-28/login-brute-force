from flask import Flask, render_template, request, redirect, url_for, flash, session
from app.security import SecurityManager
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Initialize security manager
security_manager = SecurityManager()

@app.route('/')
def index():
    """Home page with login form"""
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    """Handle login attempts"""
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    ip_address = request.remote_addr
    
    if not username or not password:
        flash('Username and password are required', 'error')
        return redirect(url_for('index'))
    
    # Check login with brute force protection
    result = security_manager.check_login(ip_address, username, password)
    
    if result['success']:
        session['logged_in'] = True
        session['username'] = username
        flash('Login successful!', 'success')
        return redirect(url_for('dashboard'))
    else:
        flash(result['message'], 'error')
        return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    """User dashboard (after successful login)"""
    if not session.get('logged_in'):
        return redirect(url_for('index'))
    
    return render_template('dashboard.html', username=session.get('username'))

@app.route('/admin')
def admin():
    """Admin panel to view security logs"""
    # Check if user is logged in as admin or recruiter
    if not session.get('logged_in') or session.get('username') not in ['admin', 'recruiter']:
        flash('Access denied. Admin or Recruiter login required.', 'error')
        return redirect(url_for('index'))
    
    stats = security_manager.get_security_stats()
    return render_template('admin.html', stats=stats)

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    flash('Logged out successfully', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)