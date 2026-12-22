import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from modules import (event_logs, network_analyzer, performance,
                     report_generator, security_checker, system_info)


ARKA_PLAN = "#1e2229"
MENU_RENGI = "#14181d"
KART_RENGI = "#2b323c"
YAZI_RENGI = "#e6e9ee"
MAVI = "#3b82c4"
GRI = "#9aa4b2"
KIRMIZI = "#e06c6c"

PROJE_KLASORU = os.path.dirname(os.path.abspath(__file__))

pencere = tk.Tk()
pencere.title("Windows 11 System Health Checker")
pencere.geometry("980x600")
pencere.configure(bg=ARKA_PLAN)

menu_cercevesi = tk.Frame(pencere, bg=MENU_RENGI, width=180)
menu_cercevesi.pack(side="left", fill="y")
icerik_cercevesi = tk.Frame(pencere, bg=ARKA_PLAN)
icerik_cercevesi.pack(side="left", fill="both", expand=True, padx=15, pady=15)

# Tablo renkleri
stil = ttk.Style()
stil.theme_use("clam")
stil.configure("Treeview", background=KART_RENGI, fieldbackground=KART_RENGI,
               foreground=YAZI_RENGI, rowheight=26)
stil.configure("Treeview.Heading", background=MENU_RENGI, foreground=MAVI)


def sayfayi_hazirla(baslik, yenile_fonksiyonu):

    for parca in icerik_cercevesi.winfo_children():
        parca.destroy()
    ust_cerceve = tk.Frame(icerik_cercevesi, bg=ARKA_PLAN)
    ust_cerceve.pack(fill="x")
    tk.Label(ust_cerceve, text=baslik, bg=ARKA_PLAN, fg=YAZI_RENGI,
             font=("Segoe UI", 18)).pack(side="left")
    tk.Button(ust_cerceve, text="Yenile", command=yenile_fonksiyonu, bg=MAVI,
              fg="white", relief="flat", padx=12).pack(side="right")
    bekleme_yazisi = tk.Label(icerik_cercevesi, text="Bilgiler alınıyor, lütfen bekleyin...",
                              bg=ARKA_PLAN, fg=GRI)
    bekleme_yazisi.pack(pady=20)
    pencere.update() 
    return bekleme_yazisi


def tablo_goster(sutunlar, satirlar):

    tablo = ttk.Treeview(icerik_cercevesi, columns=sutunlar, show="headings")
    for sutun in sutunlar:
        tablo.heading(sutun, text=sutun)
        tablo.column(sutun, width=450 if sutun == "Değer" else 140)
    tablo.tag_configure("kapali", foreground=KIRMIZI)
    tablo.tag_configure("alinamadi", foreground=GRI)
    for satir in satirlar:
        yazi = " ".join(str(parca) for parca in satir)
        etiket = ""
        if "Kapalı" in yazi:
            etiket = "kapali"
        elif "Alınamadı" in yazi:
            etiket = "alinamadi"
        tablo.insert("", "end", values=satir, tags=(etiket,))
    tablo.pack(fill="both", expand=True, pady=10)
    return tablo


def bilgi_sayfasi(baslik, veri_fonksiyonu):

    bekleme_yazisi = sayfayi_hazirla(baslik, lambda: bilgi_sayfasi(baslik, veri_fonksiyonu))
    veriler = veri_fonksiyonu()
    bekleme_yazisi.destroy()
    if any(str(deger).startswith("Alınamadı") for deger in veriler.values()):
        tk.Label(icerik_cercevesi, bg=ARKA_PLAN, fg=GRI,
                 text="Bazı bilgiler alınamadı. Programı yönetici olarak çalıştırmayı deneyin."
                 ).pack(anchor="w")
    tablo_goster(("Bilgi", "Değer"), list(veriler.items()))


def performans_sayfasi():
    bekleme_yazisi = sayfayi_hazirla("Performans", performans_sayfasi)
    veriler = performance.performans_bilgilerini_al()
    bekleme_yazisi.destroy()


    kartlar_cercevesi = tk.Frame(icerik_cercevesi, bg=ARKA_PLAN)
    kartlar_cercevesi.pack(fill="x", pady=10)
    for kart_adi, anahtar in (("CPU", "CPU kullanımı (%)"), ("RAM", "RAM kullanımı (%)"),
                              ("Disk", "Disk doluluk oranı (%)")):
        kart = tk.Frame(kartlar_cercevesi, bg=KART_RENGI, padx=20, pady=12)
        kart.pack(side="left", expand=True, fill="x", padx=5)
        tk.Label(kart, text=kart_adi, bg=KART_RENGI, fg=GRI).pack()
        tk.Label(kart, text=f"%{veriler[anahtar]}", bg=KART_RENGI, fg=MAVI,
                 font=("Segoe UI", 20)).pack()
    tablo_goster(("Bilgi", "Değer"), list(veriler.items()))


def olay_sayfasi():
    bekleme_yazisi = sayfayi_hazirla("Olay Günlükleri", olay_sayfasi)
    olaylar, hata = event_logs.olaylari_al()
    bekleme_yazisi.destroy()
    # Sayfa açılınca ekranda tüm liste görünür; rapor için de onu saklıyoruz
    event_logs.son_sonuclar = olaylar
    if olaylar is None:
        tk.Label(icerik_cercevesi, text="Olaylar okunamadı: " + hata, bg=ARKA_PLAN,
                 fg=KIRMIZI).pack(pady=20)
        return

    filtre_cercevesi = tk.Frame(icerik_cercevesi, bg=ARKA_PLAN)
    filtre_cercevesi.pack(fill="x")
    tur_secimi = ttk.Combobox(filtre_cercevesi, values=("Tümü", "Hata", "Uyarı"),
                              state="readonly", width=10)
    tur_secimi.set("Tümü")
    tur_secimi.pack(side="left")
    tk.Label(filtre_cercevesi, text="  Tarih (yyyy-aa-gg):", bg=ARKA_PLAN, fg=GRI).pack(side="left")
    tarih_kutusu = tk.Entry(filtre_cercevesi, width=12)
    tarih_kutusu.pack(side="left")
    tablo = tablo_goster(("Tarih", "Tür", "Event ID", "Kaynak"),
                         # Açıklama (5. alan) ekrandaki tabloda gösterilmez
                         [olay[:4] for olay in olaylar])

    def filtrele():
       
        secilen_tur = tur_secimi.get()
        yazilan_tarih = tarih_kutusu.get().strip()
        tablo.delete(*tablo.get_children())
        sonuclar = []  # filtreye uyan kayıtlar
        for olay in olaylar:
            if secilen_tur != "Tümü" and olay[1] != secilen_tur:
                continue
            if not olay[0].startswith(yazilan_tarih):
                continue
            tablo.insert("", "end", values=olay[:4])
            sonuclar.append(olay)
        event_logs.son_sonuclar = sonuclar  # son filtre sonucunu sakla

    tk.Button(filtre_cercevesi, text="Filtrele", command=filtrele, bg=MAVI,
              fg="white", relief="flat", padx=12).pack(side="left", padx=8)


def rapor_kaydet():

    yol = filedialog.asksaveasfilename(initialdir=os.path.join(PROJE_KLASORU, "reports"),
                                       initialfile="rapor.html", defaultextension=".html",
                                       filetypes=[("HTML dosyası", "*.html")])
    if not yol:
        return
    # Olay Günlükleri sayfası daha önce açılmadıysa rapor için kayıtları al.
    # Kullanıcı filtreleme yaptıysa son filtre sonucu korunur.
    olay_raporu = event_logs.son_sonuclar
    if olay_raporu is None:
        olay_raporu, olay_hatasi = event_logs.olaylari_al()
        event_logs.son_sonuclar = olay_raporu

    html_metni = report_generator.rapor_olustur(
        system_info.sistem_bilgilerini_al(), performance.performans_bilgilerini_al(),
        security_checker.guvenlik_bilgilerini_al(), network_analyzer.ag_bilgilerini_al(),
        olay_raporu)  # son Event Log arama/filtreleme sonuçları
    try:
        with open(yol, "w", encoding="utf-8") as dosya:
            dosya.write(html_metni)
        messagebox.showinfo("Rapor", "Rapor kaydedildi:\n" + yol)
    except OSError as hata:
        messagebox.showerror("Hata", "Rapor kaydedilemedi: " + str(hata))



menu_dugmeleri = [
    ("Sistem Bilgileri", lambda: bilgi_sayfasi("Sistem Bilgileri", system_info.sistem_bilgilerini_al)),
    ("Performans", performans_sayfasi),
    ("Güvenlik", lambda: bilgi_sayfasi("Güvenlik Kontrolü", security_checker.guvenlik_bilgilerini_al)),
    ("Ağ", lambda: bilgi_sayfasi("Ağ Analizi", network_analyzer.ag_bilgilerini_al)),
    ("Olay Günlükleri", olay_sayfasi),
    ("Rapor Oluştur", rapor_kaydet),
]
for dugme_adi, dugme_islevi in menu_dugmeleri:
    tk.Button(menu_cercevesi, text=dugme_adi, command=dugme_islevi, bg=MENU_RENGI,
              fg=YAZI_RENGI, relief="flat", anchor="w", padx=15, pady=8,
              activebackground=MAVI).pack(fill="x")

if __name__ == "__main__":
    menu_dugmeleri[0][1]() 
    pencere.mainloop()
