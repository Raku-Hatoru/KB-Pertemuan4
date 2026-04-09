import tkinter as tk
from tkinter import messagebox

# DATA PENYAKIT & GEJALA
# Struktur: "Nama Penyakit": ["Gejala1", "Gejala2", ...]
database_penyakit = {
    "Malaria Tertiana": ["nyeri_otot", "muntah", "kejang"],
    "Malaria Quartana": ["menggigil", "tidak_enak_badan", "nyeri_otot"],
    "Malaria Tropika": ["keringat_dingin", "sakit_kepala", "mimisan", "mual"],
    "Malaria Pernisiosa": ["menggigil", "tidak_enak_badan", "demam", "mimisan", "mual"]
}

# DAFTAR SEMUA GEJALA UNTUK PERTANYAAN
semua_gejala = [
    ("nyeri_otot", "Apakah Anda merasa nyeri otot?"),
    ("muntah", "Apakah Anda muntah-muntah?"),
    ("kejang", "Apakah Anda mengalami kejang-kejang?"),
    ("menggigil", "Apakah Anda sering menggigil?"),
    ("tidak_enak_badan", "Apakah Anda merasa tidak enak badan?"),
    ("keringat_dingin", "Apakah Anda keluar keringat dingin?"),
    ("sakit_kepala", "Apakah Anda merasa sakit kepala?"),
    ("mimisan", "Apakah Anda mengalami mimisan?"),
    ("mual", "Apakah Anda merasa mual?"),
    ("demam", "Apakah Anda mengalami demam?")
]

class AplikasiPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Malaria")
        self.root.geometry("400x300")
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label Pertanyaan
        self.label_tanya = tk.Label(root, text="Selamat Datang di Sistem Pakar", font=("Arial", 12), wraplength=350)
        self.label_tanya.pack(pady=20)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya)
        self.btn_mulai.pack(pady=10)

        # Frame untuk tombol jawaban (disembunyikan di awal)
        self.frame_jawaban = tk.Frame(root)
        
        self.btn_ya = tk.Button(self.frame_jawaban, text="Ya", width=10, command=lambda: self.jawab("y"))
        self.btn_ya.pack(side=tk.LEFT, padx=10)
        
        self.btn_tidak = tk.Button(self.frame_jawaban, text="Tidak", width=10, command=lambda: self.jawab("t"))
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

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
        
        for penyakit, syarat in database_penyakit.items():
            # Menggunakan logika issubset: jika semua syarat penyakit ada di gejala_set
            if set(syarat).issubset(gejala_set):
                hasil.append(penyakit)
        
        if not hasil:
            pesan = "Tidak terdeteksi penyakit malaria berdasarkan gejala tersebut."
        else:
            pesan = "Hasil Diagnosa:\n- " + "\n- ".join(hasil)
            
        messagebox.showinfo("Hasil Analisis", pesan)
        self.root.destroy() # Tutup aplikasi setelah selesai

# Menjalankan program
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakar(root)
    root.mainloop()