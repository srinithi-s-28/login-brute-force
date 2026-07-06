import requests
import time
import threading

class BruteForceTest:
    def __init__(self, base_url='http://localhost:5000'):
        self.base_url = base_url
        self.session = requests.Session()
    
    def test_normal_login(self):
        """Test normal successful login"""
        print("🧪 Testing normal login...")
        
        data = {'username': 'admin', 'password': 'password123'}
        response = self.session.post(f'{self.base_url}/login', data=data, allow_redirects=False)
        
        if response.status_code == 302:  # Redirect on success
            print("✅ Normal login successful")
        else:
            print("❌ Normal login failed")
    
    def test_brute_force_attack(self, username='admin', attempts=7):
        """Simulate brute force attack"""
        print(f"🚨 Simulating brute force attack with {attempts} attempts...")
        
        for i in range(attempts):
            data = {'username': username, 'password': f'wrong_password_{i}'}
            response = self.session.post(f'{self.base_url}/login', data=data, allow_redirects=False)
            
            print(f"Attempt {i+1}: Status {response.status_code}")
            time.sleep(0.5)  # Small delay between attempts
        
        print("🔒 Brute force attack completed. IP should be blocked now.")
    
    def test_blocked_access(self):
        """Test access after being blocked"""
        print("🚫 Testing blocked IP access...")
        
        data = {'username': 'admin', 'password': 'password123'}  # Even correct password
        response = self.session.post(f'{self.base_url}/login', data=data, allow_redirects=False)
        
        print(f"Blocked access test: Status {response.status_code}")
    
    def check_admin_panel(self):
        """Check admin panel for logs"""
        print("📊 Checking admin panel...")
        
        response = self.session.get(f'{self.base_url}/admin?key=admin123')
        if response.status_code == 200:
            print("✅ Admin panel accessible")
            print(f"Response length: {len(response.text)} characters")
        else:
            print("❌ Admin panel access failed")
    
    def run_full_test(self):
        """Run complete test suite"""
        print("=" * 50)
        print("🔐 BRUTE FORCE DETECTION TEST SUITE")
        print("=" * 50)
        
        # Test 1: Normal login
        self.test_normal_login()
        time.sleep(1)
        
        # Test 2: Brute force attack
        self.test_brute_force_attack()
        time.sleep(1)
        
        # Test 3: Try access after blocking
        self.test_blocked_access()
        time.sleep(1)
        
        # Test 4: Check admin panel
        self.check_admin_panel()
        
        print("=" * 50)
        print("✅ Test suite completed!")
        print("Check the admin panel at: http://localhost:5000/admin?key=admin123")
        print("=" * 50)

def simulate_multiple_ips():
    """Simulate attacks from multiple IPs (for advanced testing)"""
    print("🌐 Simulating multi-IP attack...")
    
    def attack_from_ip(ip_suffix):
        # This would require running from different machines or using proxies
        # For demo purposes, we'll just show the concept
        print(f"Simulating attack from IP ending in {ip_suffix}")
    
    threads = []
    for i in range(3):
        thread = threading.Thread(target=attack_from_ip, args=(i,))
        threads.append(thread)
        thread.start()
    
    for thread in threads:
        thread.join()

if __name__ == '__main__':
    # Make sure the Flask app is running before running this test
    print("Make sure the Flask app is running on http://localhost:5000")
    input("Press Enter to continue...")
    
    tester = BruteForceTest()
    tester.run_full_test()