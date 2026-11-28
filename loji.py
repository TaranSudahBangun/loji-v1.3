# Proyek Loji 1.2 - Sistem Enkripsi
# Nama: siapa? ytta
# NIM: YTTA

import re

# DISINI SUDAH BENAR: Meng-import variabel 'data_status_dunia' langsung
from data4loji import data_status_dunia  

MAKS_PERCOBAAN = 3


def panggil_darurat():
    print("\n[ALERT] KODE DARURAT TERDETEKSI: 'loji pengkhianat'!")
    print("LOJI: SAYA BUKAN PENGKHIANAT!...")
    exit()

def panggil():
    print("\n[ALERT] KODE DARURAT TERDETEKSI: 'ytta'!")
    print("LOJI: GOBLOK -loji...")
    exit()


def annex():
    print("\n[ALERT] KODE DARURAT TERDETEKSI: 'annex'!")
    print("LOJI: DILARANG KERAS UNTUK ANNEX -loji...")


def cek_darurat(teks):
    """Return True kalau kata 'annex' terdeteksi (input harus diulang).
    Kode darurat lain langsung menutup program."""
    teks_kecil = teks.lower()

    if "loji pengkhianat" in teks_kecil:
        panggil_darurat()
    if re.search(r"\bytta\b", teks_kecil):
        panggil()
    if re.search(r"\bannex\b", teks_kecil):
        annex()
        return True
    return False


def minta_input(pertanyaan):
    """Bertanya maksimal MAKS_PERCOBAAN kali, lalu berhenti."""
    for percobaan in range(1, MAKS_PERCOBAAN + 1):
        jawaban = input(pertanyaan)
        if not cek_darurat(jawaban):
            return jawaban
        print(f"(percobaan {percobaan}/{MAKS_PERCOBAAN} - input mengandung kata terlarang)\n")

    print("LOJI: TERLALU BANYAK PERCOBAAN. AKSES DITUTUP -loji")
    exit()


def jalankan_loji():
    print("=" * 55)
    print("PROYEK LOJI")
    print("=" * 55)
    print("Info: saya loji dari the long march, saya siap membantu -loji.\n")

    # 1. Input data dasar
    nama = minta_input("Masukkan Nama anda: ")

    if "helpme" in nama.lower():
        print("LOJI: hai, silakan masukkan kode negara dan sistem militer untuk akses database -loji")
        nama = minta_input("Masukkan Nama anda kembali: ")

    tujuan = minta_input("Masukkan Tujuan: ")

    print("\n--- OTENTIKASI ENKRIPSI KODE ---")

    # 2. Input enkripsi
    negara_input = minta_input("Masukkan Kode Negara (Enkripsi) : ")
    sistem_input = minta_input("Masukkan Sistem Militer         : ")

    print("\n" + "=" * 55)

    # 3. Validasi Keamanan Enkripsi (Syarat: Negara ZIRCON dan Sistem BASH)
    if negara_input.upper() == "ZIRCON" and sistem_input.upper() == "BASH":
        print("STATUS OTENTIKASI BERHASIL")
        print("=" * 55)
        print(f"Komandan        : {nama}")
        print(f"Tujuan          : {tujuan}")
        print("Status Enkripsi : selamat datang ZIRCON -loji")
        print("-" * 55)

        pilih_negara = input(
            "Cek status database negara (cth: indonesia/china): "
        ).strip().lower()
        cek_darurat(pilih_negara)

        print("\n--- HASIL PEMERINTAHAN / GEOPOLITIK ---") #<-- perhatikan stringnya ya nder kalo print ya dibawah jangan di kiri
        
        # PERBAIKAN: Memanggil langsung 'data_status_dunia' tanpa embel-embel 'data4loji.'
        #salah karena minta data from data4loji dan impornya DARI data_status_dunia
        #tapi dibawah malah minta data4loji.data_status_dunia alias minta bungkusnya sekalian harusnya cuman nulis if pilih_negara in data_status_dunia
        #gendeng 

        if pilih_negara in data_status_dunia:
            status = data_status_dunia[pilih_negara] #<--- ini bener ya nder jangan didobelin status di numpy
            print(f"Negara Dipantau  : {pilih_negara.capitalize()}")
            print(f"Status Geopolitik: {status['status'].upper()}")
            print(f"Blok Aliansi     : {status['blok']}")
            print(f"Tingkat Ancaman  : {status['ancaman']}")
            print(f"Sistem Pertahanan: {status['pertahanan']}")
            print(f"Komoditas Utama  : {status['komoditas']}")
        else:
            print(f"Negara '{pilih_negara}' tidak terdaftar dalam database Loji.")
    else:
        # Jika salah, akses ditolak
        print("STATUS OTENTIKASI GAGAL")
        print("=" * 55)
        print("Status Enkripsi : GAGAL / INVALID")
        print("[AKSES DITOLAK] Enkripsi tidak valid!")
        print("Alasan          : tidak terdaftar sebagai admin -loji")

    print("=" * 55)

# Jangan lupa panggil fungsinya di bagian paling bawah file agar kodenya berjalan:
if __name__ == "__main__": #<-- nder nder lu lupa manggil ini biar jalan kalo di run langsung
    jalankan_loji()
