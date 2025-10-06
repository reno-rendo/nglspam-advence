import requests
import time
import random
import hashlib
import uuid
from datetime import datetime
import threading
import json
import pyfiglet
from colorama import Fore, Style, init
import os
import sys
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

# Import startup functions for Windows compatibility
try:
    from startup import setup_windows_terminal
    setup_windows_terminal()
except ImportError:
    pass

init(autoreset=True)

class NgspamRyuhan:
    """Original class from basic ngl.py"""
    def __init__(self, username, message, max_attempts=1000, delay=1):
        self.username = username
        self.message = message
        self.max_attempts = max_attempts
        self.delay = delay
        self.counter = 0
        self.session = requests.Session()
        
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/109.0",
            "Accept": "*/*",
            "Accept-Language": "en-US,en;q=0.5",
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            "X-Requested-With": "XMLHttpRequest",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "Referer": f"https://ngl.link/{username}",
            "Origin": "https://ngl.link"
        }
    
    def generate_device_id(self):
        return hashlib.md5(str(uuid.uuid4()).encode()).hexdigest()[:42]
    
    def get_formatted_time(self):
        now = datetime.now()
        return now.strftime("%H:%M:%S")
    
    def send_single_message(self, attempt_number):
        try:
            formatted_time = self.get_formatted_time()
            device_id = self.generate_device_id()
            
            url = "https://ngl.link/api/submit"
            
            body = f"username={self.username}&question={self.message}&deviceId={device_id}&gameSlug=&referrer="
            
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.CYAN}[Attempt {attempt_number}] {Fore.WHITE}Sending request...")
            
            response = self.session.post(
                url,
                headers=self.headers,
                data=body,
                timeout=10
            )
            
            if response.status_code != 200:
                print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Rate limited - Status: {response.status_code}")
                return False, "rate_limited"
            else:
                self.counter += 1
                print(f"{Fore.YELLOW}[{formatted_time}] {Fore.GREEN}[Success] {Fore.WHITE}Message sent: {self.counter}")
                return True, "success"
                
        except requests.exceptions.RequestException as e:
            formatted_time = self.get_formatted_time()
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Request failed: {e}")
            return False, str(e)
    
    def run_educational_test(self):
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN}NGSPAM")
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.YELLOW}Target: {Fore.WHITE}{self.username}")
        print(f"{Fore.YELLOW}Message: {Fore.WHITE}{self.message}")
        print(f"{Fore.YELLOW}Max Attempts: {Fore.WHITE}{self.max_attempts}")
        print(f"{Fore.YELLOW}Delay: {Fore.WHITE}{self.delay} seconds")
        print(f"{Fore.CYAN}{'=' * 70}")
        
        successful_attempts = 0
        rate_limited_attempts = 0
        failed_attempts = 0
        
        for attempt in range(1, self.max_attempts + 1):
            success, reason = self.send_single_message(attempt)
            
            if success:
                successful_attempts += 1
            elif reason == "rate_limited":
                rate_limited_attempts += 1
                
                print(f"{Fore.MAGENTA}[Info] Waiting 25 seconds due to rate limit...")
                time.sleep(25)
                continue
            else:
                failed_attempts += 1
            
            if attempt < self.max_attempts:
                time.sleep(self.delay)
        
        print(f"\n{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN} RESULT SPAMING")
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN}Successful attempts: {Fore.WHITE}{successful_attempts}")
        print(f"{Fore.YELLOW}Rate limited attempts: {Fore.WHITE}{rate_limited_attempts}")
        print(f"{Fore.RED}Failed attempts: {Fore.WHITE}{failed_attempts}")
        print(f"{Fore.CYAN}Total attempts: {Fore.WHITE}{self.max_attempts}")
        
        
        if self.max_attempts > 0:
            success_rate = (successful_attempts / self.max_attempts) * 100
            print(f"{Fore.MAGENTA}Success Rate: {Fore.WHITE}{success_rate:.2f}%")
        
        print(f"{Fore.CYAN}{'=' * 70}")

class AdvancedNgspamRyuhan:
    """Enhanced class with advanced features"""
    def __init__(self, username, messages, max_attempts=1000, delay=1, threads=1, proxy_file=None, wordlist_file=None):
        self.username = username
        self.messages = messages if isinstance(messages, list) else [messages]
        self.max_attempts = max_attempts
        self.delay = delay
        self.threads = threads
        self.counter = 0
        self.successful_attempts = 0
        self.rate_limited_attempts = 0
        self.failed_attempts = 0
        self.session = requests.Session()
        
        # Load proxies if proxy file is provided
        self.proxies = []
        if proxy_file and os.path.exists(proxy_file):
            with open(proxy_file, 'r') as f:
                self.proxies = [line.strip() for line in f if line.strip()]
        
        # Load wordlist if wordlist file is provided
        if wordlist_file and os.path.exists(wordlist_file):
            with open(wordlist_file, 'r', encoding='utf-8') as f:
                self.messages = [line.strip() for line in f if line.strip()]
        
        # Default headers
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/91.0.864.59"
        ]
        
        self.update_headers()
    
    def update_headers(self):
        """Update headers with random user agent"""
        self.headers = {
            "User-Agent": random.choice(self.user_agents),
            "Accept": "*/*",
            "Accept-Language": "en-US,en;q=0.5",
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            "X-Requested-With": "XMLHttpRequest",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "Referer": f"https://ngl.link/{self.username}",
            "Origin": "https://ngl.link"
        }
    
    def get_random_proxy(self):
        """Get a random proxy from the list"""
        if self.proxies:
            proxy = random.choice(self.proxies)
            return {
                "http": f"http://{proxy}",
                "https": f"http://{proxy}"
            }
        return None
    
    def generate_device_id(self):
        return hashlib.md5(str(uuid.uuid4()).encode()).hexdigest()[:42]
    
    def get_formatted_time(self):
        now = datetime.now()
        return now.strftime("%H:%M:%S")
    
    def send_single_message(self, attempt_number):
        try:
            formatted_time = self.get_formatted_time()
            device_id = self.generate_device_id()
            
            # Get random message if using wordlist
            message = random.choice(self.messages) if len(self.messages) > 1 else self.messages[0]
            
            url = "https://ngl.link/api/submit"
            
            body = f"username={self.username}&question={message}&deviceId={device_id}&gameSlug=&referrer="
            
            # Add proxy if available
            proxies = self.get_random_proxy()
            
            # Update headers for this request
            self.update_headers()
            
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.CYAN}[Attempt {attempt_number}] {Fore.WHITE}Sending request...")
            
            response = self.session.post(
                url,
                headers=self.headers,
                data=body,
                timeout=10,
                proxies=proxies
            )
            
            if response.status_code != 200:
                if response.status_code == 429:
                    print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Rate limited - Status: {response.status_code}")
                    return False, "rate_limited"
                else:
                    print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Request failed - Status: {response.status_code}")
                    return False, "error"
            else:
                self.counter += 1
                print(f"{Fore.YELLOW}[{formatted_time}] {Fore.GREEN}[Success] {Fore.WHITE}Message sent: {self.counter} - '{message[:30]}{'...' if len(message) > 30 else ''}'")
                return True, "success"
                
        except requests.exceptions.ProxyError:
            formatted_time = self.get_formatted_time()
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Proxy error")
            return False, "proxy_error"
        except requests.exceptions.RequestException as e:
            formatted_time = self.get_formatted_time()
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Request failed: {e}")
            return False, str(e)
    
    def run_single_thread(self):
        """Run spamming in a single thread"""
        for attempt in range(1, self.max_attempts + 1):
            success, reason = self.send_single_message(attempt)
            
            if success:
                self.successful_attempts += 1
            elif reason == "rate_limited":
                self.rate_limited_attempts += 1
                print(f"{Fore.MAGENTA}[Info] Waiting 25 seconds due to rate limit...")
                time.sleep(25)
                continue
            else:
                self.failed_attempts += 1
            
            if attempt < self.max_attempts:
                # Add variable delay
                actual_delay = self.delay + random.uniform(0, 0.5)
                time.sleep(actual_delay)
    
    def run_multithreaded(self):
        """Run spamming with multiple threads"""
        total_attempts = 0
        attempts_per_thread = self.max_attempts // self.threads
        
        # If not evenly divisible, give the first few threads one extra attempt
        remaining_attempts = self.max_attempts % self.threads
        
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = []
            
            for i in range(self.threads):
                # Calculate attempts for this thread
                thread_attempts = attempts_per_thread
                if i < remaining_attempts:
                    thread_attempts += 1
                
                future = executor.submit(self.run_single_thread_with_attempts, thread_attempts, i+1)
                futures.append(future)
            
            for future in as_completed(futures):
                thread_success, thread_rate_limited, thread_failed = future.result()
                self.successful_attempts += thread_success
                self.rate_limited_attempts += thread_rate_limited
                self.failed_attempts += thread_failed
    
    def run_single_thread_with_attempts(self, attempts_for_thread, thread_id):
        """Run a specific number of attempts in a single thread"""
        thread_successful = 0
        thread_rate_limited = 0
        thread_failed = 0
        
        for attempt in range(1, attempts_for_thread + 1):
            success, reason = self.send_single_message(f"Thread-{thread_id}-Attempt-{attempt}")
            
            if success:
                thread_successful += 1
                self.successful_attempts += 1
            elif reason == "rate_limited":
                thread_rate_limited += 1
                self.rate_limited_attempts += 1
                print(f"{Fore.MAGENTA}[Thread-{thread_id}] Waiting 25 seconds due to rate limit...")
                time.sleep(25)
                continue
            else:
                thread_failed += 1
                self.failed_attempts += 1
            
            # Delay between requests in the same thread
            if attempt < attempts_for_thread:
                actual_delay = self.delay + random.uniform(0, 0.5)
                time.sleep(actual_delay)
        
        return thread_successful, thread_rate_limited, thread_failed
    
    def run_educational_test(self):
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN}ADVANCED NGSPAM")
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.YELLOW}Target: {Fore.WHITE}{self.username}")
        print(f"{Fore.YELLOW}Messages: {Fore.WHITE}{len(self.messages)} message(s) will be used")
        print(f"{Fore.YELLOW}Max Attempts: {Fore.WHITE}{self.max_attempts}")
        print(f"{Fore.YELLOW}Delay: {Fore.WHITE}{self.delay} seconds")
        print(f"{Fore.YELLOW}Threads: {Fore.WHITE}{self.threads}")
        print(f"{Fore.CYAN}{'=' * 70}")
        
        if self.threads > 1:
            print(f"{Fore.CYAN}Running in multithreaded mode with {self.threads} threads")
            self.run_multithreaded()
        else:
            print(f"{Fore.CYAN}Running in single-threaded mode")
            self.run_single_thread()
        
        print(f"\n{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN} RESULT SPAMING")
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN}Successful attempts: {Fore.WHITE}{self.successful_attempts}")
        print(f"{Fore.YELLOW}Rate limited attempts: {Fore.WHITE}{self.rate_limited_attempts}")
        print(f"{Fore.RED}Failed attempts: {Fore.WHITE}{self.failed_attempts}")
        print(f"{Fore.CYAN}Total attempts: {Fore.WHITE}{self.max_attempts}")
        
        if self.max_attempts > 0:
            success_rate = (self.successful_attempts / self.max_attempts) * 100
            print(f"{Fore.MAGENTA}Success Rate: {Fore.WHITE}{success_rate:.2f}%")
        
        print(f"{Fore.CYAN}{'=' * 70}")

class AdvancedSecurityAnalyzer:
    
    @staticmethod
    def analyze_headers(target_url):
    
        try:
            response = requests.get(target_url, timeout=10)
            
            print(f"\n{Fore.CYAN}{'=' * 50}")
            print(f"{Fore.GREEN}SECURITY HEADERS ANALYSIS")
            print(f"{Fore.CYAN}{'=' * 50}")
            
            security_headers = {
                'Content-Security-Policy': 'Missing',
                'X-Frame-Options': 'Missing', 
                'X-Content-Type-Options': 'Missing',
                'Strict-Transport-Security': 'Missing',
                'X-XSS-Protection': 'Missing'
            }
            
            for header in security_headers:
                if header in response.headers:
                    security_headers[header] = response.headers[header]
                    print(f"{Fore.GREEN}✓ {header}: {Fore.WHITE}{response.headers[header]}")
                else:
                    print(f"{Fore.RED}✗ {header}: {Fore.YELLOW}Missing")
            
            return security_headers
            
        except Exception as e:
            print(f"{Fore.RED}Error during security analysis: {e}")
            return None

def display_banner(mode="basic"):
    os.system("cls" if os.name == "nt" else "clear")
    
    try:
        banner = pyfiglet.figlet_format("NGSPAM", font="slant")
        print(Fore.CYAN + banner)
    except:
        print(f"{Fore.CYAN}{'=' * 80}")
        print(f"{Fore.GREEN}NGSPAMER")
        print(f"{Fore.CYAN}{'=' * 80}")
    
    if mode == "basic":
        print(Fore.MAGENTA + Style.BRIGHT + "✉️  NGL SPAMER".center(80))
        print(Fore.CYAN + "=" * 80)
        print(Fore.YELLOW + " Developer: " + Fore.WHITE + "Reno Rendo")
        print(Fore.YELLOW + "🔗 GitHub: " + Fore.WHITE + "@reno.rendo11")
        print(Fore.YELLOW + "💧  Status: " + Fore.WHITE + "UNLIMITED FREE")
    else:
        print(Fore.MAGENTA + Style.BRIGHT + "✉️  ADVANCED NGL SPAMER".center(80))
        print(Fore.CYAN + "=" * 80)
        print(Fore.YELLOW + " Developer: " + Fore.WHITE + "Reno Rendo")
        print(Fore.YELLOW + "🔗 GitHub: " + Fore.WHITE + "@reno.rendo11")
        print(Fore.YELLOW + "💧  Status: " + Fore.WHITE + "ADVANCED EDITION")

    print(Fore.CYAN + "=" * 80)
    print()

def load_wordlist(filename):
    """Load messages from a wordlist file"""
    if not os.path.exists(filename):
        print(f"{Fore.RED}Wordlist file not found: {filename}")
        return []
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            messages = [line.strip() for line in f if line.strip()]
        return messages
    except Exception as e:
        print(f"{Fore.RED}Error reading wordlist file: {e}")
        return []

def run_basic_mode():
    """Run the original basic mode from ngl.py"""
    display_banner("basic")
    
    print(f"\n{Fore.CYAN}Masukan data pengguna:")
    username = input(f"{Fore.YELLOW}Username target: {Fore.WHITE}").strip()
    
    if not username:
        print(f"{Fore.RED}Username tidak boleh kosong!")
        return
        
    message = input(f"{Fore.YELLOW}Pesan testing: {Fore.WHITE}").strip()
    
    if not message:
        print(f"{Fore.RED}Pesan tidak boleh kosong!")
        return
    
    try:
        max_attempts = int(input(f"{Fore.YELLOW}Max attempts (default 100): {Fore.WHITE}") or "100")
        delay = float(input(f"{Fore.YELLOW}Delay antara request detik (default 1): {Fore.WHITE}") or "1")
    except ValueError:
        print(f"{Fore.RED}Input tidak valid, menggunakan default values")
        max_attempts = 100
        delay = 1
    
    
    if max_attempts > 1000:
        print(f"{Fore.RED}Max attempts terlalu tinggi, dibatasi ke 1000 untuk safety")
        max_attempts = 1000
    
    if delay < 0.5:
        print(f"{Fore.YELLOW}Delay terlalu pendek, meningkatkan ke 0.5 detik untuk menghindari rate limit")
        delay = 0.5
    
    
    print(f"\n{Fore.CYAN}{'=' * 50}")
    print(f"{Fore.GREEN}TARGET CONFIRMATION")
    print(f"{Fore.CYAN}{'=' * 50}")
    print(f"{Fore.YELLOW}Target: {Fore.WHITE}{username}")
    print(f"{Fore.YELLOW}Message: {Fore.WHITE}{message}")
    print(f"{Fore.YELLOW}Max Attempts: {Fore.WHITE}{max_attempts}")
    print(f"{Fore.YELLOW}Delay: {Fore.WHITE}{delay} detik")
    print(f"{Fore.CYAN}{'=' * 50}")
    
    confirm = input(f"\n{Fore.GREEN}ARE YOU SURE? (y/n): ").strip().lower()
    
    if confirm not in ['y', 'ya', 'yes']:
        print(f"{Fore.YELLOW}Testing dibatalkan.")
        return
    
    # Jalankan testing
    print(f"\n{Fore.GREEN}Start spamming...\n")
    Ryuhan = NgspamRyuhan(
        username=username,
        message=message,
        max_attempts=max_attempts,
        delay=delay
    )
    
    Ryuhan.run_educational_test()

def run_advanced_mode():
    """Run the advanced mode with all features"""
    parser = argparse.ArgumentParser(description="Advanced NGL Spammer")
    parser.add_argument("-u", "--username", help="Target username")
    parser.add_argument("-m", "--message", help="Message to send")
    parser.add_argument("-mw", "--wordlist", help="File containing messages to use randomly")
    parser.add_argument("-p", "--proxy", help="File containing proxies to use")
    parser.add_argument("-t", "--threads", type=int, default=1, help="Number of threads to use")
    parser.add_argument("-a", "--attempts", type=int, default=100, help="Max attempts")
    parser.add_argument("-d", "--delay", type=float, default=1.0, help="Delay between requests")
    
    args = parser.parse_args()
    
    display_banner("advanced")
    
    # Use command line arguments if provided, otherwise ask for input
    if args.username:
        username = args.username
    else:
        print(f"\n{Fore.CYAN}Masukan data pengguna:")
        username = input(f"{Fore.YELLOW}Username target: {Fore.WHITE}").strip()
    
    if not username:
        print(f"{Fore.RED}Username tidak boleh kosong!")
        return
    
    # Determine messages to use
    messages = []
    if args.wordlist:
        messages = load_wordlist(args.wordlist)
        if not messages:
            print(f"{Fore.RED}No messages loaded from wordlist!")
            return
    elif args.message:
        messages = [args.message]
    else:
        message = input(f"{Fore.YELLOW}Pesan testing: {Fore.WHITE}").strip()
        if not message:
            print(f"{Fore.RED}Pesan tidak boleh kosong!")
            return
        messages = [message]
    
    # Set other parameters
    max_attempts = args.attempts
    delay = args.delay
    threads = args.threads
    
    # Validate parameters
    if max_attempts > 10000:
        print(f"{Fore.RED}Max attempts terlalu tinggi, dibatasi ke 10000 untuk safety")
        max_attempts = 10000
    
    if delay < 0.1:
        print(f"{Fore.YELLOW}Delay terlalu pendek, meningkatkan ke 0.1 detik untuk menghindari rate limit")
        delay = 0.1
    
    if threads < 1:
        threads = 1
    elif threads > 10:
        print(f"{Fore.YELLOW}Terlalu banyak threads, mengatur ke 10 untuk keamanan")
        threads = 10
    
    print(f"\n{Fore.CYAN}{'=' * 50}")
    print(f"{Fore.GREEN}TARGET CONFIRMATION")
    print(f"{Fore.CYAN}{'=' * 50}")
    print(f"{Fore.YELLOW}Target: {Fore.WHITE}{username}")
    print(f"{Fore.YELLOW}Messages: {Fore.WHITE}{len(messages)} message(s) will be used")
    print(f"{Fore.YELLOW}Max Attempts: {Fore.WHITE}{max_attempts}")
    print(f"{Fore.YELLOW}Delay: {Fore.WHITE}{delay} detik")
    print(f"{Fore.YELLOW}Threads: {Fore.WHITE}{threads}")
    print(f"{Fore.CYAN}{'=' * 50}")
    
    # Only ask for confirmation if not using command line arguments
    if not (args.username and args.message):
        confirm = input(f"\n{Fore.GREEN}ARE YOU SURE? (y/n): ").strip().lower()
        
        if confirm not in ['y', 'ya', 'yes']:
            print(f"{Fore.YELLOW}Testing dibatalkan.")
            return
    
    # Jalankan testing
    print(f"\n{Fore.GREEN}Start spamming...\n")
    Ryuhan = AdvancedNgspamRyuhan(
        username=username,
        messages=messages,
        max_attempts=max_attempts,
        delay=delay,
        threads=threads,
        proxy_file=args.proxy,
        wordlist_file=args.wordlist
    )
    
    Ryuhan.run_educational_test()

def main():
    print("Pilih mode:")
    print("1. Basic Mode (original ngl.py)")
    print("2. Mode Lanjutan (dengan semua fitur)")
    
    choice = input("Masukkan pilihan (1 atau 2): ").strip()
    
    if choice == "1":
        run_basic_mode()
    elif choice == "2":
        # For advanced mode, we need to handle arguments
        # If no arguments provided, simulate empty arguments
        import sys
        if len(sys.argv) == 1:  # No command line args provided
            # Set default values to simulate interactive mode
            sys.argv.extend(['--username', ''])  # Empty username to trigger input
        
        run_advanced_mode()
    else:
        print("Invalid choice. Running Basic Mode by default.")
        run_basic_mode()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Script dihentikan oleh user.")
    except Exception as e:
        print(f"\n{Fore.RED}Terjadi error: {e}")