import tkinter as tk
from tkinter import messagebox

# DATA PENYAKIT & GEJALA
# Struktur: "Nama Penyakit": ["Gejala1", "Gejala2", ...]
database_kerusakan = {
    "Masalah RAM": ["layar_biru_bsod", "sering_hang", "bunyi_beep_berulang"],
    "Masalah Harddisk/SSD": ["booting_lama", "file_sering_corrupt", "suara_berisik_disk"],
    "Overheat (Panas Berlebih)": ["laptop_tiba_tiba_mati", "kipas_berisik", "bawah_laptop_panas"],
    "Masalah Power Supply/Baterai": ["tidak_bisa_nyala", "baterai_cepat_habis", "mati_saat_kabel_lepas"],
    "Masalah VGA/Layar": ["layar_bergaris", "gambar_pecah", "layar_blank_tapi_nyala"]
}

# DAFTAR SEMUA GEJALA UNTUK PERTANYAAN
semua_gejala = [
    ("layar_biru_bsod", "Apakah sering muncul layar biru (BSOD)?"),
    ("sering_hang", "Apakah komputer sering tiba-tiba membeku (hang)?"),
    ("bunyi_beep_berulang", "Apakah terdengar bunyi beep saat dinyalakan?"),
    ("booting_lama", "Apakah proses masuk ke Windows/OS sangat lama?"),
    ("file_sering_corrupt", "Apakah file Anda sering rusak atau hilang sendiri?"),
    ("suara_berisik_disk", "Apakah terdengar suara gesekan dari dalam laptop?"),
    ("laptop_tiba_tiba_mati", "Apakah laptop sering mati mendadak saat dipakai?"),
    ("kipas_berisik", "Apakah suara kipas terdengar sangat kencang?"),
    ("bawah_laptop_panas", "Apakah bagian bawah laptop terasa sangat panas?"),
    ("tidak_bisa_nyala", "Apakah perangkat tidak mau menyala sama sekali?"),
    ("layar_bergaris", "Apakah muncul garis-garis pada layar?"),
    ("gambar_pecah", "Apakah tampilan gambar di layar terlihat pecah/artifak?")
]

class AplikasiPakarKomputer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Kerusakan PC")
        self.root.geometry("450x350")
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Judul Utama
        self.label_judul = tk.Label(root, text="💻 Diagnosa Kerusakan Perangkat", font=("Arial", 14, "bold"))
        self.label_judul.pack(pady=10)

        # Label Pertanyaan
        self.label_tanya = tk.Label(root, text="Klik tombol di bawah untuk memulai analisa.", font=("Arial", 11), wraplength=380)
        self.label_tanya.pack(pady=20)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", font=("Arial", 10), bg="#4CAF50", fg="white", 
                                padx=20, pady=10, command=self.mulai_tanya)
        self.btn_mulai.pack(pady=10)

        # Frame untuk tombol jawaban
        self.frame_jawaban = tk.Frame(root)
        
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=12, bg="#2196F3", fg="white", 
                                command=lambda: self.jawab("y"))
        self.btn_ya.pack(side=tk.LEFT, padx=15)
        
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=12, bg="#F44336", fg="white", 
                                command=lambda: self.jawab("t"))
        self.btn_tidak.pack(side=tk.LEFT, padx=15)

    def mulai_tanya(self):
        self.btn_mulai.pack_forget() # Sembunyikan tombol mulai
        self.frame_jawaban.pack(pady=10) # Tampilkan tombol Ya/Tidak
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=teks)
        else:
            self.proses_diagnosa()

    def jawab(self, pilihan):
        if pilihan == "y":
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)
        
        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_diagnosa(self):
        hasil = []
        gejala_set = set(self.gejala_terpilih)
        
        for kerusakan, syarat in database_kerusakan.items():
            # Jika minimal satu atau semua gejala syarat terpenuhi (bisa disesuaikan)
            # Di sini kita pakai issubset (harus memenuhi semua syarat di DB)
            if set(syarat).issubset(gejala_set):
                hasil.append(kerusakan)
        
        if not hasil:
            # Jika tidak ada yang cocok sempurna, cari yang gejalanya paling mendekati
            pesan = "Maaf, sistem tidak menemukan kerusakan yang spesifik. Disarankan membawa ke teknisi."
        else:
            pesan = "Berdasarkan gejala yang Anda berikan, kemungkinan terjadi:\n\n"
            for h in hasil:
                pesan += f"✅ {h}\n"
            
        messagebox.showinfo("Hasil Diagnosa", pesan)
        self.root.destroy()# Tutup aplikasi setelah selesai

# Menjalankan program
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakarKomputer(root)
    root.mainloop()