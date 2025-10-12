import socket

HOST = '127.0.0.1'  
PORT = 65432        

PESAN_KIRIM = "Halo! saya client egi , saya terhubung!"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    try:
        print("Mencoba terhubung ke server...")
        s.connect((HOST, PORT))
        print("Koneksi berhasil!")
        
        s.sendall(PESAN_KIRIM.encode('utf-8'))
        print(f"Pesan terkirim: '{PESAN_KIRIM}'")
        
        data = s.recv(1024)
        pesan_balasan = data.decode('utf-8')
        print(f"Balasan dari server: '{pesan_balasan}'")
        
    except ConnectionRefusedError:
        print("Koneksi ditolak! Pastikan server sudah berjalan.")
    
print("Client selesai.")