import socket

# Konfigurasi Server Tujuan
HOST = '127.0.0.1'  # Harus sama dengan IP server
PORT = 65432        # Harus sama dengan port server

# Pesan yang akan dikirim
PESAN_KIRIM = "Halo! Saya sudah terhubung!"

# Membuat objek socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    try:
        print("Mencoba terhubung ke server...")
        # Menghubungkan ke server
        s.connect((HOST, PORT))
        print("Koneksi berhasil!")
        
        # Mengirimkan pesan
        s.sendall(PESAN_KIRIM.encode('utf-8'))
        print(f"Pesan terkirim: '{PESAN_KIRIM}'")
        
        # Menerima balasan dari server
        data = s.recv(1024)
        pesan_balasan = data.decode('utf-8')
        print(f"Balasan dari server: '{pesan_balasan}'")
        
    except ConnectionRefusedError:
        print("Koneksi ditolak! Pastikan server sudah berjalan.")
    
print("Client selesai.")