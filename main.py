import socket
from datetime import datetime
import argparse

def port_scanner(target, ports):
    print(f"[*] Tarama başlatıldı: {target}")
    print(f"[*] Zaman: {datetime.now()}\n")
    
    try:
        for port in ports:
            # AF_INET: IPv4, SOCK_STREAM: TCP bağlantısı
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            socket.setdefaulttimeout(1) # 1 saniye bekle, cevap yoksa geç
            
            # Bağlantıyı dene (0 dönerse başarılıdır)
            result = s.connect_ex((target, port))
            if result == 0:
                print(f"[+] Port {port}: AÇIK")
            s.close()
    except Exception as e:
        print(f"[!] Hata: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-t", "--target", help="Hedef IP veya Domain", required=True)
    args = parser.parse_args()
    
    # En yaygın siber güvenlik portları
    common_ports = [21, 22, 23, 25, 53, 80, 110, 443, 3389]
    port_scanner(args.target, common_ports)