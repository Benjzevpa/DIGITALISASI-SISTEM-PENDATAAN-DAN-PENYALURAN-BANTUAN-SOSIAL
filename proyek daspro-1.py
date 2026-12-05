data_penerima = []
data_bantuan = []
data_distribusi = []

def menu_utama():
    print("\n============================================")
    print("   SISTEM DISTRIBUSI DAN PENDATAAN BANSOS   ")
    print("============================================")
    print("1. Tambah Data Penerima")
    print("2. Tampilkan Data Penerima")
    print("3. Cek Kelayakan Penerima")
    print("4. Kelola Jenis Bantuan")
    print("5. Tampilkan Bantuan")
    print("6. Distribusi Bantuan")
    print("7. Laporan Distribusi")
    print("8. Keluar")
    print("============================================")



def hitung_kelayakan(penerima):

    penghasilan_per_kapita = (
        penerima["penghasilan_keluarga"]
        / penerima["jumlah_anggota"]
    )

    poin = 0

    if penghasilan_per_kapita <= 750000:
        poin += 2

    elif penghasilan_per_kapita <= 1500000:
        poin += 1

    if penerima["usia"] >= 60:
        poin += 1

    if penerima["disabilitas"] == "ya":
        poin += 1

    if penerima["jumlah_tanggungan"] >= 3:
        poin += 1

    if poin >= 2:
        status = "Layak"
    else:
        status = "Tidak Layak"

    return status, poin, penghasilan_per_kapita



def tambah_penerima():
    print("\n========== TAMBAH DATA PENERIMA ==========")

    id_penerima = len(data_penerima) + 1

    nama = input("Masukkan nama penerima: ")
    alamat = input("Masukkan alamat: ")
    pekerjaan = input("Masukkan pekerjaan: ")

    while True:
        penghasilan = input("Penghasilan keluarga per bulan: Rp")

        if penghasilan.isdigit():
            penghasilan_keluarga = int(penghasilan)

            if penghasilan_keluarga >= 0:
                break
            else:
                print("Penghasilan tidak boleh negatif!")
        else:
            print("Input harus berupa angka! Silahkan coba lagi.")

    while True:
        jumlah_anggota = int(input("Jumlah anggota keluarga: "))

        if jumlah_anggota >= 1:
            break
        else:
            print("Jumlah anggota keluarga minimal 1 orang!")

    jumlah_tanggungan = int(
        input("Jumlah tanggungan: ")
    )

    usia = int(input("Masukkan usia: "))

    disabilitas = input(
        "Apakah memiliki disabilitas? (ya/tidak): "
    ).lower()

    penerima = {
        "id": id_penerima,
        "nama": nama,
        "alamat": alamat,
        "pekerjaan": pekerjaan,
        "penghasilan_keluarga": penghasilan_keluarga,
        "jumlah_anggota": jumlah_anggota,
        "jumlah_tanggungan": jumlah_tanggungan,
        "usia": usia,
        "disabilitas": disabilitas
    }

    data_penerima.append(penerima)

    print("\nData penerima berhasil ditambahkan!")
    print("ID Penerima:", id_penerima)



def tampilkan_penerima():
    print("\n========== DATA PENERIMA BANSOS ==========")

    if len(data_penerima) == 0:
        print("Belum ada data penerima!")

    else:
        for penerima in data_penerima:
            print("------------------------------------------")
            print("ID Penerima          :", penerima["id"])
            print("Nama                 :", penerima["nama"])
            print("Alamat               :", penerima["alamat"])
            print("Pekerjaan            :", penerima["pekerjaan"])
            print("Penghasilan Keluarga : Rp", penerima["penghasilan_keluarga"])
            print("Jumlah Anggota       :", penerima["jumlah_anggota"])
            print("Jumlah Tanggungan    :", penerima["jumlah_tanggungan"])
            print("Usia                 :", penerima["usia"])
            print("Disabilitas          :", penerima["disabilitas"])

    print("------------------------------------------")



def cek_kelayakan():
    print("\n========== CEK KELAYAKAN BANSOS ==========")

    if len(data_penerima) == 0:
        print("Belum ada data penerima!")

    else:
        for penerima in data_penerima:

            status, poin, per_kapita = hitung_kelayakan(penerima)

            print("------------------------------------------")
            print("ID Penerima           :", penerima["id"])
            print("Nama                  :", penerima["nama"])
            print("Pekerjaan             :", penerima["pekerjaan"])
            print("Usia                  :", penerima["usia"])
            print("Disabilitas           :", penerima["disabilitas"])
            print("Penghasilan per Kapita: Rp", per_kapita)
            print("Total Poin            :", poin)
            print("Status                :", status)

    print("------------------------------------------")



def kelola_bantuan():
    print("\n========== KELOLA JENIS BANTUAN ==========")

    jenis_bantuan = input("Masukkan jenis bantuan: ")
    stok = int(input("Masukkan jumlah stok bantuan: "))
    satuan = input("Masukkan satuan bantuan (kg/liter/rak): ")

    bantuan = {
        "id": len(data_bantuan) + 1,
        "jenis": jenis_bantuan,
        "stok": stok,
        "satuan": satuan
    }

    data_bantuan.append(bantuan)

    print("\nJenis bantuan berhasil ditambahkan!")
    print("Jenis Bantuan :", jenis_bantuan)
    print("Jumlah Stok   :", stok, satuan)



def tampilkan_bantuan():
    print("\n========== DAFTAR JENIS BANTUAN ==========")

    if len(data_bantuan) == 0:
        print("Belum ada jenis bantuan yang tersedia!")
    else:
        for bantuan in data_bantuan:
            print("---------------------------------------------")
            print("ID Bantuan  :", bantuan["id"])
            print("Jenis       :", bantuan["jenis"])
            print("Stok        :", bantuan["stok"])
                       
    print("---------------------------------------------")    



def distribusi_bantuan():
    print("\n========== DISTRIBUSI BANTUAN ==========")

    if len(data_penerima) == 0 or len(data_bantuan) == 0:
        print("Data penerima atau bantuan belum tersedia!")
        return

    print("\nDAFTAR PENERIMA:")
    for penerima in data_penerima:
        print(penerima["id"], "-", penerima["nama"])

    id_penerima = int(input("\nMasukkan ID Penerima: "))

    penerima_dipilih = None

    for penerima in data_penerima:
        if penerima["id"] == id_penerima:
            penerima_dipilih = penerima
            break

    if penerima_dipilih is None:
        print("ID penerima tidak ditemukan!")
        return

    status, poin, per_kapita = hitung_kelayakan(penerima_dipilih)

    if status == "Tidak Layak":
        print("Penerima tidak memenuhi kriteria kelayakan!")
        print("Total Poin:", poin)
        return

    print("Penerima dinyatakan layak.")
    print("Total Poin:", poin)

    while True:
        print("\nDAFTAR BANTUAN:")

        for bantuan in data_bantuan:
            print(
                bantuan["id"], "-", bantuan["jenis"],
                "| Stok:", bantuan["stok"], bantuan["satuan"]
            )

        print("0 - Selesai memilih bantuan")

        id_bantuan = int(input("\nMasukkan ID bantuan: "))

        if id_bantuan == 0:
            break

        bantuan_dipilih = None

        for bantuan in data_bantuan:
            if bantuan["id"] == id_bantuan:
                bantuan_dipilih = bantuan
                break

        if bantuan_dipilih is None:
            print("ID bantuan tidak ditemukan!")
            continue

        if bantuan_dipilih["stok"] <= 0:
            print("Stok bantuan sudah habis!")
            continue

        while True:
            jumlah = int(input(
                "Masukkan jumlah bantuan yang disalurkan: "
            ))

            if jumlah <= 0:
                print("Jumlah bantuan harus lebih dari 0!")

            elif jumlah > bantuan_dipilih["stok"]:
                print("Jumlah bantuan melebihi stok tersedia!")

            else:
                break

        bantuan_dipilih["stok"] -= jumlah

        distribusi = {
            "id_penerima": penerima_dipilih["id"],
            "penerima": penerima_dipilih["nama"],
            "bantuan": bantuan_dipilih["jenis"],
            "jumlah": jumlah,
            "satuan": bantuan_dipilih["satuan"]
        }

        data_distribusi.append(distribusi)

        print("\nBantuan berhasil disalurkan!")
        print("ID Penerima :", penerima_dipilih["id"])
        print("Penerima    :", penerima_dipilih["nama"])
        print("Bantuan     :", bantuan_dipilih["jenis"])
        print("Jumlah      :", jumlah, bantuan_dipilih["satuan"])
        print(
            "Sisa stok:",
            bantuan_dipilih["stok"],
            bantuan_dipilih["satuan"]
        )

    print("\nProses distribusi telah selesai.")




def laporan_distribusi():
    print("\n========== LAPORAN DISTRIBUSI BANSOS ==========")

    if len(data_distribusi) == 0:
        print("Belum ada bantuan yang didistribusikan!")
        return

    total_penerima = 0
    total_transaksi = 0

    for penerima in data_penerima:
        daftar_bantuan = []
        for distribusi in data_distribusi:
            if distribusi["id_penerima"] == penerima["id"]:
                daftar_bantuan.append(distribusi)

        if len(daftar_bantuan) > 0:
            total_penerima += 1

            print("\n------------------------------------------")
            print("ID Penerima   :", penerima["id"])
            print("Nama Penerima :", penerima["nama"])
            print("Alamat        :", penerima["alamat"])
            print("------------------------------------------")
            print("BANTUAN YANG DITERIMA:")

            for nomor, bantuan in enumerate(daftar_bantuan, start=1):

                print(
                    nomor, ".",
                    bantuan["bantuan"],
                    "-", bantuan["jumlah"],
                    bantuan["satuan"]
                )
                total_transaksi += 1

    print("\n========== RINGKASAN DISTRIBUSI ==========")
    print("Total Penerima  :", total_penerima)
    print("Total Transaksi :", total_transaksi)
    print("==========================================")


while True:
    menu_utama()
    pilihan = input("Masukkan pilihan menu (1-8) : ")

    if pilihan == "1":
        tambah_penerima()
    elif pilihan == "2":
        tampilkan_penerima()
    elif pilihan == "3":
        cek_kelayakan()
    elif pilihan == "4":
        kelola_bantuan()
    elif pilihan == "5":
        tampilkan_bantuan()
    elif pilihan == "6":
        distribusi_bantuan()
    elif pilihan == "7":
        laporan_distribusi()
    elif pilihan == "8":
        print("Terima kasih telah menggunakan program!")
        break
    else:
        print("Pilihan tidak valid!")
        