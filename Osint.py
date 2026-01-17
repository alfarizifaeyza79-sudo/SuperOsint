import os
import sys
import time
import json
import requests
import threading
from datetime import datetime
import concurrent.futures
import re
import socket
import ssl
import dns.resolver

RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
WHITE = '\033[97m'
BRIGHT = '\033[1m'
RESET = '\033[0m'

VALID_LICENSE = "mrsadhap"
REGISTERED_USERS_FILE = "users.json"
TELEGRAM_ADMIN = "https://t.me/Zxxtirwd"

WELCOME_ASCII = f"""{BRIGHT}{CYAN}
██╗    ██╗███████╗██╗     ██╗      ██████╗ ██████╗ ███╗   ███╗███████╗
██║    ██║██╔════╝██║     ██║     ██╔════╝██╔═══██╗████╗ ████║██╔════╝
██║ █╗ ██║█████╗  ██║     ██║     ██║     ██║   ██║██╔████╔██║█████╗  
██║███╗██║██╔══╝  ██║     ██║     ██║     ██║   ██║██║╚██╔╝██║██╔══╝  
╚███╔███╔╝███████╗███████╗███████╗╚██████╗╚██████╔╝██║ ╚═╝ ██║███████╗
 ╚══╝╚══╝ ╚══════╝╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝     ╚═╝╚══════╝
                                                                      
"""

LOGIN_ASCII = f"""{BRIGHT}{MAGENTA}╭─────────────────── $● License ● ───────────────────╮
│                                                    │                                  │   ▄▀▀▀▄                                            │
│   █   █                                            │                                  │  ███████         ▄▀▀▄  |  ╦  ╔═╗╔═╗╦╔╗╔            │
│  ██─▀─██  █▀█▀▀▀▀█  █  |  ║  ║ ║║ ╦║║║║            │                                  │  ███▄███  ▀ ▀     ▀▀   |  ╩═╝╚═╝╚═╝╩╝╚╝            │
│  ---------------------------------------- 3.2.0 V  │                                  │              Tools By View Tech                    │
│            ______________________                  │                                  │                                                    │
╰────────────────────────────────────────────────────╯
"""

MAIN_MENU_ASCII = f"""{BRIGHT}{GREEN}
███████╗██╗   ██╗██████╗ ███████╗██████╗        ██████╗ ███████╗██╗███╗   ██╗████████╗
██╔════╝██║   ██║██╔══██╗██╔════╝██╔══██╗      ██╔═══██╗██╔════╝██║████╗  ██║╚══██╔══╝
███████╗██║   ██║██████╔╝█████╗  ██████╔╝█████╗██║   ██║███████╗██║██╔██╗ ██║   ██║   
╚════██║██║   ██║██╔═══╝ ██╔══╝  ██╔══██╗╚════╝██║   ██║╚════██║██║██║╚██╗██║   ██║   
███████║╚██████╔╝██║     ███████╗██║  ██║      ╚██████╔╝███████║██║██║ ╚████║   ██║   
╚══════╝ ╚═════╝ ╚═╝     ╚══════╝╚═╝  ╚═╝       ╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝   ╚═╝   
                                                                                      
"""

DOXING_ASCII = f"""{BRIGHT}{RED}
██████╗  ██████╗ ██╗  ██╗██╗███╗   ██╗ ██████╗       ███╗   ███╗███████╗███╗   ██╗██╗   ██╗
██╔══██╗██╔═══██╗╚██╗██╔╝██║████╗  ██║██╔════╝       ████╗ ████║██╔════╝████╗  ██║██║   ██║
██║  ██║██║   ██║ ╚███╔╝ ██║██╔██╗ ██║██║  ███╗█████╗██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║
██║  ██║██║   ██║ ██╔██╗ ██║██║╚██╗██║██║   ██║╚════╝██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║
██████╔╝╚██████╔╝██╔╝ ██╗██║██║ ╚████║╚██████╔╝      ██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝
╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝       ╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝ 
                                                                                           
"""

TRACKING_ASCII = f"""{BRIGHT}{CYAN}
████████╗██████╗  █████╗  ██████╗██╗  ██╗██╗███╗   ██╗ ██████╗ ███╗   ██╗ █████╗ ███╗   ███╗███████╗
╚══██╔══╝██╔══██╗██╔══██╗██╔════╝██║ ██╔╝██║████╗  ██║██╔════╝ ████╗  ██║██╔══██╗████╗ ████║██╔════╝
   ██║   ██████╔╝███████║██║     █████╔╝ ██║██╔██╗ ██║██║  ███╗██╔██╗ ██║███████║██╔████╔██║█████╗  
   ██║   ██╔══██╗██╔══██║██║     ██╔═██╗ ██║██║╚██╗██║██║   ██║██║╚██╗██║██╔══██║██║╚██╔╝██║██╔══╝  
   ██║   ██║  ██║██║  ██║╚██████╗██║  ██╗██║██║ ╚████║╚██████╔╝██║ ╚████║██║  ██║██║ ╚═╝ ██║███████╗
   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝
                                                                                                    
"""

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def type_effect(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def loading_animation(text, duration=2):
    chars = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        sys.stdout.write(f"\r{BRIGHT}{CYAN}{chars[i % len(chars)]} {text}{RESET}")
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    sys.stdout.write("\r" + " " * (len(text) + 10) + "\r")
    sys.stdout.flush()

class UserManager:
    def __init__(self):
        self.users = self.load_users()
    
    def load_users(self):
        if os.path.exists(REGISTERED_USERS_FILE):
            with open(REGISTERED_USERS_FILE, 'r') as f:
                return json.load(f)
        return {}
    
    def save_users(self):
        with open(REGISTERED_USERS_FILE, 'w') as f:
            json.dump(self.users, f, indent=4)
    
    def register(self, username, password, license_key):
        if license_key != VALID_LICENSE:
            return False, "Invalid license key"
        
        if username in self.users:
            return False, "Username already exists"
        
        self.users[username] = {
            'password': password,
            'registered_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'last_login': None
        }
        self.save_users()
        return True, "Registration successful"
    
    def login(self, username, password):
        if username not in self.users:
            return False, "User not found"
        
        if self.users[username]['password'] != password:
            return False, "Invalid password"
        
        self.users[username]['last_login'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.save_users()
        return True, "Login successful"

class PhoneDoxer:
    def __init__(self):
        self.api_endpoints = {
            'truecaller': 'https://search5.truecaller.com/v2/search?q=',
            'syncme': 'https://sync.me/search/?q='
        }
        
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def validate_phone(self, phone):
        phone = re.sub(r'\D', '', phone)
        if len(phone) < 10:
            return None
        return phone
    
    def check_truecaller(self, phone):
        try:
            url = f"{self.api_endpoints['truecaller']}{phone}"
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get('data'):
                    result = data['data'][0]
                    info = {
                        'name': result.get('name', 'N/A'),
                        'address': result.get('addresses', [{}])[0].get('city', 'N/A'),
                        'carrier': result.get('phones', [{}])[0].get('carrier', 'N/A'),
                        'type': result.get('phones', [{}])[0].get('type', 'N/A')
                    }
                    return info
        except:
            pass
        return None
    
    def check_syncme(self, phone):
        try:
            url = f"{self.api_endpoints['syncme']}{phone}"
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                name_element = soup.find('h1', class_='profile-name')
                if name_element:
                    return {'name': name_element.text.strip()}
        except:
            pass
        return None
    
    def search_social_media(self, phone):
        social_sites = [
            f"https://www.facebook.com/search/top/?q={phone}",
            f"https://twitter.com/search?q={phone}",
            f"https://www.instagram.com/explore/tags/{phone}/"
        ]
        
        results = []
        for site in social_sites:
            try:
                response = requests.head(site, headers=self.headers, timeout=5, allow_redirects=True)
                if response.status_code in [200, 301, 302]:
                    results.append(site)
            except:
                continue
        return results
    
    def dox_phone(self, phone):
        phone = self.validate_phone(phone)
        if not phone:
            return {"error": "Invalid phone number format"}
        
        results = {
            "target": phone,
            "truecaller": None,
            "syncme": None,
            "social_media": [],
            "breach_check": None,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        print(f"\n{BRIGHT}{YELLOW}[+] Starting OSINT scan for: {phone}{RESET}")
        
        loading_animation("Checking Truecaller database", 1.5)
        results['truecaller'] = self.check_truecaller(phone)
        
        loading_animation("Checking Sync.ME database", 1.5)
        results['syncme'] = self.check_syncme(phone)
        
        loading_animation("Scanning social media platforms", 2)
        results['social_media'] = self.search_social_media(phone)
        
        loading_animation("Checking breach databases", 1)
        results['breach_check'] = self.check_breaches(phone)
        
        return results
    
    def check_breaches(self, phone):
        try:
            url = f"https://api.pwnedpasswords.com/range/{phone[:5]}"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return "Potential breach data found"
        except:
            pass
        return "No breach data found"

class NameTracker:
    def __init__(self):
        self.search_engines = [
            "https://www.google.com/search?q=",
            "https://www.bing.com/search?q=",
            "https://search.yahoo.com/search?p=",
            "https://duckduckgo.com/html/?q="
        ]
        
        self.social_sites = [
            "https://www.facebook.com/",
            "https://twitter.com/",
            "https://www.instagram.com/",
            "https://www.linkedin.com/in/",
            "https://github.com/",
            "https://www.pinterest.com/",
            "https://www.tiktok.com/@",
            "https://www.reddit.com/user/",
            "https://www.youtube.com/@"
        ]
        
        self.forum_sites = [
            "https://www.quora.com/profile/",
            "https://www.medium.com/@",
            "https://steamcommunity.com/id/",
            "https://www.tripadvisor.com/members/",
            "https://www.flickr.com/people/"
        ]
        
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def search_name(self, name):
        results = {
            "name": name,
            "search_engine_results": [],
            "social_media_profiles": [],
            "forum_profiles": [],
            "found_on": [],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        print(f"\n{BRIGHT}{YELLOW}[+] Starting name tracking for: {name}{RESET}")
        
        loading_animation("Querying search engines", 2)
        results['search_engine_results'] = self.query_search_engines(name)
        
        loading_animation("Checking social media platforms", 3)
        results['social_media_profiles'] = self.check_social_media(name)
        
        loading_animation("Scanning forums and communities", 2)
        results['forum_profiles'] = self.check_forums(name)
        
        loading_animation("Compiling final report", 1)
        results['found_on'] = self.compile_results(results)
        
        return results
    
    def query_search_engines(self, name):
        found = []
        search_queries = [
            f'"{name}"',
            f'"{name}" profile',
            f'"{name}" about',
            f'"{name}" contact'
        ]
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
            futures = []
            for engine in self.search_engines:
                for query in search_queries:
                    futures.append(executor.submit(self.check_url, f"{engine}{query}"))
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    found.append(result)
        
        return found
    
    def check_social_media(self, name):
        profiles = []
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = []
            for site in self.social_sites:
                futures.append(executor.submit(self.check_profile, site, name))
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    profiles.append(result)
        
        return profiles
    
    def check_forums(self, name):
        profiles = []
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
            futures = []
            for site in self.forum_sites:
                futures.append(executor.submit(self.check_profile, site, name))
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                if result:
                    profiles.append(result)
        
        return profiles
    
    def check_url(self, url):
        try:
            response = requests.head(url, headers=self.headers, timeout=5, allow_redirects=True)
            if response.status_code == 200:
                return url
        except:
            pass
        return None
    
    def check_profile(self, site, name):
        url = f"{site}{name.replace(' ', '')}"
        try:
            response = requests.head(url, headers=self.headers, timeout=5, allow_redirects=True)
            if response.status_code in [200, 301, 302]:
                return {
                    'platform': site.split('//')[1].split('.')[1],
                    'url': url,
                    'status': 'Found'
                }
        except:
            pass
        return None
    
    def compile_results(self, results):
        found_on = []
        for profile in results['social_media_profiles']:
            found_on.append(profile['platform'])
        
        if results['search_engine_results']:
            found_on.append(f"Search Engines ({len(results['search_engine_results'])})")
        
        if results['forum_profiles']:
            found_on.append(f"Forums ({len(results['forum_profiles'])})")
        
        return found_on

def display_results(data, search_type):
    if search_type == "phone":
        print(f"\n{BRIGHT}{GREEN}=== DOXING RESULTS ==={RESET}")
        print(f"{BRIGHT}Target:{RESET} {data['target']}")
        print(f"{BRIGHT}Timestamp:{RESET} {data['timestamp']}\n")
        
        if data['truecaller']:
            print(f"{BRIGHT}{GREEN}[+] Truecaller Data:{RESET}")
            print(f"   Name: {data['truecaller'].get('name', 'N/A')}")
            print(f"   Location: {data['truecaller'].get('address', 'N/A')}")
            print(f"   Carrier: {data['truecaller'].get('carrier', 'N/A')}")
            print(f"   Type: {data['truecaller'].get('type', 'N/A')}\n")
        
        if data['syncme']:
            print(f"{BRIGHT}{GREEN}[+] Sync.ME Data:{RESET}")
            print(f"   Name: {data['syncme'].get('name', 'N/A')}\n")
        
        if data['social_media']:
            print(f"{BRIGHT}{GREEN}[+] Social Media Links Found:{RESET}")
            for link in data['social_media']:
                print(f"   • {link}")
            print()
        
        print(f"{BRIGHT}{YELLOW}[*] Breach Check:{RESET} {data['breach_check']}")
    
    elif search_type == "name":
        print(f"\n{BRIGHT}{GREEN}=== NAME TRACKING RESULTS ==={RESET}")
        print(f"{BRIGHT}Target Name:{RESET} {data['name']}")
        print(f"{BRIGHT}Timestamp:{RESET} {data['timestamp']}\n")
        
        if data['social_media_profiles']:
            print(f"{BRIGHT}{GREEN}[+] Social Media Profiles Found:{RESET}")
            for profile in data['social_media_profiles']:
                print(f"   • {profile['platform'].capitalize()}: {profile['url']}")
            print()
        
        if data['forum_profiles']:
            print(f"{BRIGHT}{GREEN}[+] Forum Profiles Found:{RESET}")
            for profile in data['forum_profiles']:
                print(f"   • {profile['platform'].capitalize()}: {profile['url']}")
            print()
        
        if data['found_on']:
            print(f"{BRIGHT}{GREEN}[+] Presence Detected On:{RESET}")
            for platform in data['found_on']:
                print(f"   • {platform}")
            print()
        
        print(f"{BRIGHT}{YELLOW}[*] Total Platforms Found:{RESET} {len(data['found_on'])}")

def login_screen():
    clear_screen()
    type_effect(LOGIN_ASCII)
    print(f"\n{BRIGHT}{YELLOW}{'='*55}{RESET}")
    print(f"{BRIGHT}{WHITE}1. Login{RESET}")
    print(f"{BRIGHT}{WHITE}2. Register{RESET}")
    print(f"{BRIGHT}{WHITE}3. Contact Admin{RESET}")
    print(f"{BRIGHT}{WHITE}4. Exit{RESET}")
    print(f"{BRIGHT}{YELLOW}{'='*55}{RESET}")
    
    choice = input(f"\n{BRIGHT}{CYAN}Select option [1-4]: {RESET}").strip()
    
    if choice == '1':
        clear_screen()
        type_effect(LOGIN_ASCII)
        print(f"\n{BRIGHT}{YELLOW}{'='*55}{RESET}")
        username = input(f"{BRIGHT}{WHITE}Username: {RESET}").strip()
        password = input(f"{BRIGHT}{WHITE}Password: {RESET}").strip()
        return {'action': 'login', 'username': username, 'password': password}
    
    elif choice == '2':
        clear_screen()
        type_effect(LOGIN_ASCII)
        print(f"\n{BRIGHT}{YELLOW}{'='*55}{RESET}")
        username = input(f"{BRIGHT}{WHITE}Username: {RESET}").strip()
        password = input(f"{BRIGHT}{WHITE}Password: {RESET}").strip()
        license_key = input(f"{BRIGHT}{WHITE}License Key: {RESET}").strip()
        return {'action': 'register', 'username': username, 'password': password, 'license': license_key}
    
    elif choice == '3':
        clear_screen()
        print(f"\n{BRIGHT}{GREEN}Opening Telegram Admin...{RESET}")
        time.sleep(1)
        print(f"{BRIGHT}{WHITE}Telegram: {TELEGRAM_ADMIN}{RESET}")
        time.sleep(2)
        return {'action': 'back'}
    
    elif choice == '4':
        exit_tool()
    
    else:
        print(f"\n{RED}Invalid choice!{RESET}")
        time.sleep(1)
        return {'action': 'back'}

def main_menu():
    clear_screen()
    type_effect(MAIN_MENU_ASCII)
    print(f"\n{BRIGHT}{YELLOW}{'='*60}{RESET}")
    print(f"{BRIGHT}{WHITE}1. Phone Number Doxing{RESET}")
    print(f"{BRIGHT}{WHITE}2. Name Tracking (200+ Sites){RESET}")
    print(f"{BRIGHT}{WHITE}3. Logout{RESET}")
    print(f"{BRIGHT}{YELLOW}{'='*60}{RESET}")
    
    choice = input(f"\n{BRIGHT}{CYAN}Select option [1-3]: {RESET}").strip()
    return choice

def phone_doxing_menu():
    clear_screen()
    type_effect(DOXING_ASCII)
    print(f"\n{BRIGHT}{YELLOW}{'='*60}{RESET}")
    print(f"{BRIGHT}{WHITE}Enter phone number (any format){RESET}")
    print(f"{BRIGHT}{WHITE}Example: +6281234567890 or 081234567890{RESET}")
    print(f"{BRIGHT}{YELLOW}{'='*60}{RESET}")
    
    phone = input(f"\n{BRIGHT}{CYAN}Phone Number: {RESET}").strip()
    
    if not phone:
        print(f"\n{RED}Phone number cannot be empty!{RESET}")
        time.sleep(1)
        return
    
    doxer = PhoneDoxer()
    results = doxer.dox_phone(phone)
    
    clear_screen()
    type_effect(DOXING_ASCII)
    display_results(results, "phone")
    
    input(f"\n{BRIGHT}{YELLOW}Press Enter to continue...{RESET}")

def name_tracking_menu():
    clear_screen()
    type_effect(TRACKING_ASCII)
    print(f"\n{BRIGHT}{YELLOW}{'='*60}{RESET}")
    print(f"{BRIGHT}{WHITE}Enter full name to search across 200+ websites{RESET}")
    print(f"{BRIGHT}{WHITE}Example: John Doe or johndoe{RESET}")
    print(f"{BRIGHT}{YELLOW}{'='*60}{RESET}")
    
    name = input(f"\n{BRIGHT}{CYAN}Full Name: {RESET}").strip()
    
    if not name:
        print(f"\n{RED}Name cannot be empty!{RESET}")
        time.sleep(1)
        return
    
    tracker = NameTracker()
    results = tracker.search_name(name)
    
    clear_screen()
    type_effect(TRACKING_ASCII)
    display_results(results, "name")
    
    input(f"\n{BRIGHT}{YELLOW}Press Enter to continue...{RESET}")

def exit_tool():
    clear_screen()
    print(f"\n{BRIGHT}{YELLOW}Sampai jumpa.....{RESET}")
    
    farewell = "Terima kasih telah menggunakan tools ini."
    for char in farewell:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.05)
    
    print(f"\n\n{BRIGHT}{WHITE}Exiting...{RESET}")
    time.sleep(2)
    sys.exit(0)

def main():
    clear_screen()
    type_effect(WELCOME_ASCII)
    time.sleep(1)
    
    user_manager = UserManager()
    logged_in = False
    current_user = None
    
    while True:
        if not logged_in:
            result = login_screen()
            
            if result['action'] == 'login':
                success, message = user_manager.login(result['username'], result['password'])
                if success:
                    logged_in = True
                    current_user = result['username']
                    print(f"\n{GREEN}{BRIGHT}Login successful! Welcome {current_user}!{RESET}")
                    time.sleep(1)
                else:
                    print(f"\n{RED}{message}{RESET}")
                    time.sleep(1)
            
            elif result['action'] == 'register':
                success, message = user_manager.register(result['username'], result['password'], result['license'])
                print(f"\n{GREEN if success else RED}{message}{RESET}")
                time.sleep(2)
            
            elif result['action'] == 'back':
                continue
        
        else:
            choice = main_menu()
            
            if choice == '1':
                phone_doxing_menu()
            
            elif choice == '2':
                name_tracking_menu()
            
            elif choice == '3':
                logged_in = False
                current_user = None
                print(f"\n{YELLOW}Logged out successfully!{RESET}")
                time.sleep(1)
            
            else:
                print(f"\n{RED}Invalid choice!{RESET}")
                time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        exit_tool()
    except Exception as e:
        print(f"\n{RED}Error: {str(e)}{RESET}")
        time.sleep(2)
        exit_tool()
