import sqlite3
import datetime
from contextlib import contextmanager

class Database:
    def __init__(self, db_path='login_security.db'):
        self.db_path = db_path
        self.init_db()
    
    @contextmanager
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()
    
    def init_db(self):
        """Initialize database tables"""
        with self.get_connection() as conn:
            # Login attempts table
            conn.execute('''
                CREATE TABLE IF NOT EXISTS login_attempts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ip_address TEXT NOT NULL,
                    username TEXT NOT NULL,
                    status TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Blocked IPs table
            conn.execute('''
                CREATE TABLE IF NOT EXISTS blocked_ips (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ip_address TEXT UNIQUE NOT NULL,
                    blocked_until DATETIME NOT NULL,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
    
    def log_attempt(self, ip_address, username, status):
        """Log login attempt"""
        with self.get_connection() as conn:
            conn.execute(
                'INSERT INTO login_attempts (ip_address, username, status) VALUES (?, ?, ?)',
                (ip_address, username, status)
            )
            conn.commit()
    
    def get_failed_attempts(self, ip_address, minutes=2):
        """Get failed attempts for IP in last N minutes (regardless of username)"""
        with self.get_connection() as conn:
            cursor = conn.execute(
                'SELECT COUNT(*) as count FROM login_attempts WHERE ip_address = ? AND status = "FAILED" AND datetime(timestamp) > datetime("now", "-" || ? || " minutes")',
                (ip_address, minutes)
            )
            count = cursor.fetchone()['count']
            print(f"DEBUG: IP {ip_address} has {count} failed attempts in last {minutes} minutes")
            return count
    
    def block_ip(self, ip_address, minutes=10):
        """Block IP for N minutes"""
        with self.get_connection() as conn:
            conn.execute(
                'INSERT OR REPLACE INTO blocked_ips (ip_address, blocked_until) VALUES (?, datetime("now", "+" || ? || " minutes"))',
                (ip_address, minutes)
            )
            conn.commit()
    
    def is_ip_blocked(self, ip_address):
        """Check if IP is currently blocked"""
        with self.get_connection() as conn:
            cursor = conn.execute(
                'SELECT blocked_until FROM blocked_ips WHERE ip_address = ? AND blocked_until > datetime("now")',
                (ip_address,)
            )
            return cursor.fetchone() is not None
    
    def get_all_blocked_ips(self):
        """Get all blocked IPs (including expired ones)"""
        with self.get_connection() as conn:
            cursor = conn.execute(
                'SELECT * FROM blocked_ips ORDER BY created_at DESC'
            )
            return cursor.fetchall()
    
    def get_recent_attempts(self, limit=50):
        """Get recent login attempts"""
        with self.get_connection() as conn:
            cursor = conn.execute(
                'SELECT * FROM login_attempts ORDER BY timestamp DESC LIMIT ?',
                (limit,)
            )
            return cursor.fetchall()