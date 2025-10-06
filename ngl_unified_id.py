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

# Impor fungsi startup untuk kompatibilitas Windows
try:
    from startup import setup_windows_terminal
    setup_windows_terminal()
except ImportError:
    pass

init(autoreset=True)

class NgspamRyuhan:
    """Kelas asli dari basic ngl.py"""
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
            
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.CYAN}[Percobaan {attempt_number}] {Fore.WHITE}Mengirim permintaan...")
            
            response = self.session.post(
                url,
                headers=self.headers,
                data=body,
                timeout=10
            )
            
            if response.status_code != 200:
                print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Pembatasan - Status: {response.status_code}")
                return False, "rate_limited"
            else:
                self.counter += 1
                print(f"{Fore.YELLOW}[{formatted_time}] {Fore.GREEN}[Berhasil] {Fore.WHITE}Pesan terkirim: {self.counter}")
                return True, "success"
                
        except requests.exceptions.RequestException as e:
            formatted_time = self.get_formatted_time()
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Permintaan gagal: {e}")
            return False, str(e)
    
    def run_educational_test(self):
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN}NGSPAM")
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.YELLOW}Target: {Fore.WHITE}{self.username}")
        print(f"{Fore.YELLOW}Pesan: {Fore.WHITE}{self.message}")
        print(f"{Fore.YELLOW}Maksimal Percobaan: {Fore.WHITE}{self.max_attempts}")
        print(f"{Fore.YELLOW}Delay: {Fore.WHITE}{self.delay} detik")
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
                
                print(f"{Fore.MAGENTA}[Info] Menunggu 25 detik karena pembatasan...")
                time.sleep(25)
                continue
            else:
                failed_attempts += 1
            
            if attempt < self.max_attempts:
                time.sleep(self.delay)
        
        print(f"\n{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN} HASIL SPAMMING")
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN}Percobaan sukses: {Fore.WHITE}{successful_attempts}")
        print(f"{Fore.YELLOW}Percobaan terbatasi: {Fore.WHITE}{rate_limited_attempts}")
        print(f"{Fore.RED}Percobaan gagal: {Fore.WHITE}{failed_attempts}")
        print(f"{Fore.CYAN}Total percobaan: {Fore.WHITE}{self.max_attempts}")
        
        
        if self.max_attempts > 0:
            success_rate = (successful_attempts / self.max_attempts) * 100
            print(f"{Fore.MAGENTA}Tingkat Keberhasilan: {Fore.WHITE}{success_rate:.2f}%")
        
        print(f"{Fore.CYAN}{'=' * 70}")

class AdvancedNgspamRyuhan:
    """Kelas lanjutan dengan fitur-fitur canggih"""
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
        
        # Muat proxy jika file proxy disediakan
        self.proxies = []
        if proxy_file and os.path.exists(proxy_file):
            with open(proxy_file, 'r') as f:
                self.proxies = [line.strip() for line in f if line.strip()]
        
        # Muat wordlist jika file wordlist disediakan
        if wordlist_file and os.path.exists(wordlist_file):
            with open(wordlist_file, 'r', encoding='utf-8') as f:
                self.messages = [line.strip() for line in f if line.strip()]
        
        # Header default
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/91.0.864.59"
        ]
        
        self.update_headers()
    
    def update_headers(self):
        """Perbarui header dengan user agent acak"""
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
        """Dapatkan proxy acak dari daftar"""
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
            
            # Dapatkan pesan acak jika menggunakan wordlist
            message = random.choice(self.messages) if len(self.messages) > 1 else self.messages[0]
            
            url = "https://ngl.link/api/submit"
            
            body = f"username={self.username}&question={message}&deviceId={device_id}&gameSlug=&referrer="
            
            # Tambahkan proxy jika tersedia
            proxies = self.get_random_proxy()
            
            # Perbarui header untuk permintaan ini
            self.update_headers()
            
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.CYAN}[Percobaan {attempt_number}] {Fore.WHITE}Mengirim permintaan...")
            
            response = self.session.post(
                url,
                headers=self.headers,
                data=body,
                timeout=10,
                proxies=proxies
            )
            
            if response.status_code != 200:
                if response.status_code == 429:
                    print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Pembatasan - Status: {response.status_code}")
                    return False, "rate_limited"
                else:
                    print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Permintaan gagal - Status: {response.status_code}")
                    return False, "error"
            else:
                self.counter += 1
                print(f"{Fore.YELLOW}[{formatted_time}] {Fore.GREEN}[Berhasil] {Fore.WHITE}Pesan terkirim: {self.counter} - '{message[:30]}{'...' if len(message) > 30 else ''}'")
                return True, "success"
                
        except requests.exceptions.ProxyError:
            formatted_time = self.get_formatted_time()
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Masalah proxy")
            return False, "proxy_error"
        except requests.exceptions.RequestException as e:
            formatted_time = self.get_formatted_time()
            print(f"{Fore.YELLOW}[{formatted_time}] {Fore.RED}[Error] Permintaan gagal: {e}")
            return False, str(e)
    
    def run_single_thread(self):
        """Jalankan spamming dalam satu thread"""
        for attempt in range(1, self.max_attempts + 1):
            success, reason = self.send_single_message(attempt)
            
            if success:
                self.successful_attempts += 1
            elif reason == "rate_limited":
                self.rate_limited_attempts += 1
                print(f"{Fore.MAGENTA}[Info] Menunggu 25 detik karena pembatasan...")
                time.sleep(25)
                continue
            else:
                self.failed_attempts += 1
            
            if attempt < self.max_attempts:
                # Tambahkan delay variabel
                actual_delay = self.delay + random.uniform(0, 0.5)
                time.sleep(actual_delay)
    
    def run_multithreaded(self):
        """Jalankan spamming dengan banyak thread"""
        total_attempts = 0
        attempts_per_thread = self.max_attempts // self.threads
        
        # Jika tidak habis dibagi, beri thread pertama tambahan satu percobaan
        remaining_attempts = self.max_attempts % self.threads
        
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = []
            
            for i in range(self.threads):
                # Hitung percobaan untuk thread ini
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
        """Jalankan sejumlah percobaan tertentu dalam satu thread"""
        thread_successful = 0
        thread_rate_limited = 0
        thread_failed = 0
        
        for attempt in range(1, attempts_for_thread + 1):
            success, reason = self.send_single_message(f"Thread-{thread_id}-Percobaan-{attempt}")
            
            if success:
                thread_successful += 1
                self.successful_attempts += 1
            elif reason == "rate_limited":
                thread_rate_limited += 1
                self.rate_limited_attempts += 1
                print(f"{Fore.MAGENTA}[Thread-{thread_id}] Menunggu 25 detik karena pembatasan...")
                time.sleep(25)
                continue
            else:
                thread_failed += 1
                self.failed_attempts += 1
            
            # Delay antar permintaan dalam thread yang sama
            if attempt < attempts_for_thread:
                actual_delay = self.delay + random.uniform(0, 0.5)
                time.sleep(actual_delay)
        
        return thread_successful, thread_rate_limited, thread_failed
    
    def run_educational_test(self):
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN}NGSPAM LANJUTAN")
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.YELLOW}Target: {Fore.WHITE}{self.username}")
        print(f"{Fore.YELLOW}Pesan: {Fore.WHITE}{len(self.messages)} pesan akan digunakan")
        print(f"{Fore.YELLOW}Maksimal Percobaan: {Fore.WHITE}{self.max_attempts}")
        print(f"{Fore.YELLOW}Delay: {Fore.WHITE}{self.delay} detik")
        print(f"{Fore.YELLOW}Thread: {Fore.WHITE}{self.threads}")
        print(f"{Fore.CYAN}{'=' * 70}")
        
        if self.threads > 1:
            print(f"{Fore.CYAN}Berjalan dalam mode multithread dengan {self.threads} thread")
            self.run_multithreaded()
        else:
            print(f"{Fore.CYAN}Berjalan dalam mode single-thread")
            self.run_single_thread()
        
        print(f"\n{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN} HASIL SPAMMING")
        print(f"{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.GREEN}Percobaan sukses: {Fore.WHITE}{self.successful_attempts}")
        print(f"{Fore.YELLOW}Percobaan terbatasi: {Fore.WHITE}{self.rate_limited_attempts}")
        print(f"{Fore.RED}Percobaan gagal: {Fore.WHITE}{self.failed_attempts}")
        print(f"{Fore.CYAN}Total percobaan: {Fore.WHITE}{self.max_attempts}")
        
        if self.max_attempts > 0:
            success_rate = (self.successful_attempts / self.max_attempts) * 100
            print(f"{Fore.MAGENTA}Tingkat Keberhasilan: {Fore.WHITE}{success_rate:.2f}%")
        
        print(f"{Fore.CYAN}{'=' * 70}")

class AdvancedSecurityAnalyzer:
    
    @staticmethod
    def analyze_headers(target_url):
    
        try:
            response = requests.get(target_url, timeout=10)
            
            print(f"\n{Fore.CYAN}{'=' * 50}")
            print(f"{Fore.GREEN}ANALISIS HEADER KEAMANAN")
            print(f"{Fore.CYAN}{'=' * 50}")
            
            security_headers = {
                'Content-Security-Policy': 'Tidak Tersedia',
                'X-Frame-Options': 'Tidak Tersedia', 
                'X-Content-Type-Options': 'Tidak Tersedia',
                'Strict-Transport-Security': 'Tidak Tersedia',
                'X-XSS-Protection': 'Tidak Tersedia'
            }
            
            for header in security_headers:
                if header in response.headers:
                    security_headers[header] = response.headers[header]
                    print(f"{Fore.GREEN}✓ {header}: {Fore.WHITE}{response.headers[header]}")
                else:
                    print(f"{Fore.RED}✗ {header}: {Fore.YELLOW}Tidak Tersedia")
            
            return security_headers
            
        except Exception as e:
            print(f"{Fore.RED}Error saat analisis keamanan: {e}")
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
        print(Fore.MAGENTA + Style.BRIGHT + "✉️  NGL SPAMER LANJUTAN".center(80))
        print(Fore.CYAN + "=" * 80)
        print(Fore.YELLOW + " Developer: " + Fore.WHITE + "Reno Rendo")
        print(Fore.YELLOW + "🔗 GitHub: " + Fore.WHITE + "@reno.rendo11")
        print(Fore.YELLOW + "💧  Status: " + Fore.WHITE + "EDISI LANJUTAN")

    print(Fore.CYAN + "=" * 80)
    print()

def load_wordlist(filename):
    """Muat pesan dari file wordlist"""
    if not os.path.exists(filename):
        print(f"{Fore.RED}File wordlist tidak ditemukan: {filename}")
        return []
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            messages = [line.strip() for line in f if line.strip()]
        return messages
    except Exception as e:
        print(f"{Fore.RED}Error membaca file wordlist: {e}")
        return []

def run_basic_mode():
    """Jalankan mode dasar asli dari ngl.py"""
    display_banner("basic")
    
    print(f"\n{Fore.CYAN}Masukkan data pengguna:")
    username = input(f"{Fore.YELLOW}Username target: {Fore.WHITE}").strip()
    
    if not username:
        print(f"{Fore.RED}Username tidak boleh kosong!")
        return
        
    message = input(f"{Fore.YELLOW}Pesan testing: {Fore.WHITE}").strip()
    
    if not message:
        print(f"{Fore.RED}Pesan tidak boleh kosong!")
        return
    
    try:
        max_attempts = int(input(f"{Fore.YELLOW}Maksimal percobaan (default 100): {Fore.WHITE}") or "100")
        delay = float(input(f"{Fore.YELLOW}Delay antara request detik (default 1): {Fore.WHITE}") or "1")
    except ValueError:
        print(f"{Fore.RED}Input tidak valid, menggunakan nilai default")
        max_attempts = 100
        delay = 1
    
    
    if max_attempts > 1000:
        print(f"{Fore.RED}Maksimal percobaan terlalu tinggi, dibatasi ke 1000 untuk keamanan")
        max_attempts = 1000
    
    if delay < 0.5:
        print(f"{Fore.YELLOW}Delay terlalu pendek, meningkatkan ke 0.5 detik untuk menghindari pembatasan")
        delay = 0.5
    
    
    print(f"\n{Fore.CYAN}{'=' * 50}")
    print(f"{Fore.GREEN}KONFIRMASI TARGET")
    print(f"{Fore.CYAN}{'=' * 50}")
    print(f"{Fore.YELLOW}Target: {Fore.WHITE}{username}")
    print(f"{Fore.YELLOW}Pesan: {Fore.WHITE}{message}")
    print(f"{Fore.YELLOW}Maksimal Percobaan: {Fore.WHITE}{max_attempts}")
    print(f"{Fore.YELLOW}Delay: {Fore.WHITE}{delay} detik")
    print(f"{Fore.CYAN}{'=' * 50}")
    
    confirm = input(f"\n{Fore.GREEN}APAKAH ANDA YAKIN? (y/t): ").strip().lower()
    
    if confirm not in ['y', 'ya', 'yes']:
        print(f"{Fore.YELLOW}Testing dibatalkan.")
        return
    
    # Jalankan testing
    print(f"\n{Fore.GREEN}Mulai spamming...\n")
    Ryuhan = NgspamRyuhan(
        username=username,
        message=message,
        max_attempts=max_attempts,
        delay=delay
    )
    
    Ryuhan.run_educational_test()

def run_advanced_mode():
    """Jalankan mode lanjutan dengan semua fitur"""
    parser = argparse.ArgumentParser(description="NGL Spammer Lanjutan")
    parser.add_argument("-u", "--username", help="Username target")
    parser.add_argument("-m", "--message", help="Pesan yang akan dikirim")
    parser.add_argument("-mw", "--wordlist", help="File berisi pesan yang akan digunakan secara acak")
    parser.add_argument("-p", "--proxy", help="File berisi proxy yang akan digunakan")
    parser.add_argument("-t", "--threads", type=int, default=1, help="Jumlah thread yang akan digunakan")
    parser.add_argument("-a", "--attempts", type=int, default=100, help="Maksimal percobaan")
    parser.add_argument("-d", "--delay", type=float, default=1.0, help="Delay antara permintaan")
    
    args = parser.parse_args()
    
    display_banner("advanced")
    
    # Gunakan argumen command line jika disediakan, jika tidak tanyakan input
    if args.username:
        username = args.username
    else:
        print(f"\n{Fore.CYAN}Masukkan data pengguna:")
        username = input(f"{Fore.YELLOW}Username target: {Fore.WHITE}").strip()
    
    if not username:
        print(f"{Fore.RED}Username tidak boleh kosong!")
        return
    
    # Tentukan pesan yang akan digunakan
    messages = []
    if args.wordlist:
        messages = load_wordlist(args.wordlist)
        if not messages:
            print(f"{Fore.RED}Tidak ada pesan yang dimuat dari wordlist!")
            return
    elif args.message:
        messages = [args.message]
    else:
        message = input(f"{Fore.YELLOW}Pesan testing: {Fore.WHITE}").strip()
        if not message:
            print(f"{Fore.RED}Pesan tidak boleh kosong!")
            return
        messages = [message]
    
    # Tetapkan parameter lainnya
    max_attempts = args.attempts
    delay = args.delay
    threads = args.threads
    
    # Validasi parameter
    if max_attempts > 10000:
        print(f"{Fore.RED}Maksimal percobaan terlalu tinggi, dibatasi ke 10000 untuk keamanan")
        max_attempts = 10000
    
    if delay < 0.1:
        print(f"{Fore.YELLOW}Delay terlalu pendek, meningkatkan ke 0.1 detik untuk menghindari pembatasan")
        delay = 0.1
    
    if threads < 1:
        threads = 1
    elif threads > 10:
        print(f"{Fore.YELLOW}Terlalu banyak thread, mengatur ke 10 untuk keamanan")
        threads = 10
    
    print(f"\n{Fore.CYAN}{'=' * 50}")
    print(f"{Fore.GREEN}KONFIRMASI TARGET")
    print(f"{Fore.CYAN}{'=' * 50}")
    print(f"{Fore.YELLOW}Target: {Fore.WHITE}{username}")
    print(f"{Fore.YELLOW}Pesan: {Fore.WHITE}{len(messages)} pesan akan digunakan")
    print(f"{Fore.YELLOW}Maksimal Percobaan: {Fore.WHITE}{max_attempts}")
    print(f"{Fore.YELLOW}Delay: {Fore.WHITE}{delay} detik")
    print(f"{Fore.YELLOW}Thread: {Fore.WHITE}{threads}")
    print(f"{Fore.CYAN}{'=' * 50}")
    
    # Hanya tanyakan konfirmasi jika tidak menggunakan argumen command line
    if not (args.username and args.message):
        confirm = input(f"\n{Fore.GREEN}APAKAH ANDA YAKIN? (y/t): ").strip().lower()
        
        if confirm not in ['y', 'ya', 'yes']:
            print(f"{Fore.YELLOW}Testing dibatalkan.")
            return
    
    # Jalankan testing
    print(f"\n{Fore.GREEN}Mulai spamming...\n")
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
    print("1. Mode Dasar (original ngl.py)")
    print("2. Mode Lanjutan (dengan semua fitur)")
    
    choice = input("Masukkan pilihan (1 atau 2): ").strip()
    
    if choice == "1":
        run_basic_mode()
    elif choice == "2":
        # Untuk mode lanjutan, kita perlu menangani argumen
        # Jika tidak ada argumen command line yang diberikan, simulasi argumen kosong
        import sys
        if len(sys.argv) == 1:  # Tidak ada argumen command line yang diberikan
            # Tetapkan nilai default untuk simulasi mode interaktif
            sys.argv.extend(['--username', ''])  # Username kosong untuk memicu input
        
        run_advanced_mode()
    else:
        print("Pilihan tidak valid. Menjalankan Mode Dasar secara default.")
        run_basic_mode()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Script dihentikan oleh user.")
    except Exception as e:
        print(f"\n{Fore.RED}Terjadi error: {e}")