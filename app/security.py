from app.database import Database

class SecurityManager:
    def __init__(self):
        self.db = Database()
        self.max_attempts = 3
        self.time_window = 2  # minutes
        self.block_duration = 10  # minutes
    
    def check_login(self, ip_address, username, password):
        """Check login and handle brute force detection"""
        # Check if IP is already blocked
        if self.db.is_ip_blocked(ip_address):
            self.db.log_attempt(ip_address, username, 'BLOCKED')
            return {'success': False, 'message': 'IP blocked due to too many failed attempts'}
        
        # Simple authentication (demo purposes)
        is_valid = self._authenticate(username, password)
        
        if is_valid:
            self.db.log_attempt(ip_address, username, 'SUCCESS')
            return {'success': True, 'message': 'Login successful'}
        else:
            self.db.log_attempt(ip_address, username, 'FAILED')
            
            # Check if this IP should be blocked
            failed_count = self.db.get_failed_attempts(ip_address, self.time_window)
            print(f"DEBUG: IP {ip_address} has {failed_count} failed attempts")
            
            if failed_count >= self.max_attempts:
                self.db.block_ip(ip_address, self.block_duration)
                print(f"DEBUG: IP {ip_address} blocked for {self.block_duration} minutes")
                return {'success': False, 'message': f'Too many failed attempts. IP blocked for {self.block_duration} minutes'}
            
            remaining = self.max_attempts - failed_count
            return {'success': False, 'message': f'Invalid credentials. {remaining} attempts remaining'}
    
    def _authenticate(self, username, password):
        """Simple authentication - demo purposes only"""
        # Demo credentials
        valid_users = {
            'admin': 'password123',
            'user': 'user123',
            'demo': 'demo123',
            'recruiter': 'recruit123'
        }
        return valid_users.get(username) == password
    
    def get_security_stats(self):
        """Get security statistics for admin panel"""
        blocked_ips = self.db.get_all_blocked_ips()
        recent_attempts = self.db.get_recent_attempts(20)
        
        return {
            'blocked_ips': blocked_ips,
            'recent_attempts': recent_attempts,
            'total_blocked': len(blocked_ips)
        }