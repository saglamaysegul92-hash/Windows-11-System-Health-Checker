import html
from datetime import datetime

CSS = """body{font-family:Segoe UI,Arial;background:#1e2229;color:#e6e9ee;max-width:900px;margin:auto;padding:20px}
h1,h2{color:#5aa0e0}table{border-collapse:collapse;width:100%}
td{border:1px solid #3a424d;padding:6px;overflow-wrap:anywhere}td:first-child{width:35%;background:#2b323c}
.olaylar th{border:1px solid #3a424d;padding:6px;text-align:left;background:#2b323c}
.olaylar td:first-child{width:auto}.olaylar td:nth-child(-n+3){white-space:nowrap}"""


def tablo_olustur(baslik, veriler):

    satirlar = ""
    for ad, deger in veriler.items():
    
        satirlar += f"<tr><td>{html.escape(str(ad))}</td><td>{html.escape(str(deger))}</td></tr>\n"
    return f"<h2>{baslik}</h2>\n<table>\n{satirlar}</table>\n"


def olay_tablosu_olustur(olaylar):
    baslik = "<h2>Windows Event Logs</h2>\n"
    if olaylar is None:
        return baslik + "<p>Olay kayıtları henüz görüntülenmedi veya okunamadı.</p>\n"
    if not olaylar:
        return baslik + "<p>Son arama/filtreleme sonucunda hiç olay kaydı bulunamadı.</p>\n"

    satirlar = ""
    for tarih, seviye, olay_id, kaynak, aciklama in olaylar:
        hucreler = (olay_id, tarih, seviye, kaynak, aciklama or "Açıklama yok")
    
        satirlar += "<tr>" + "".join(f"<td>{html.escape(h)}</td>" for h in hucreler) + "</tr>\n"

    return (baslik + f"<p>Kayıt sayısı: {len(olaylar)}</p>\n<table class='olaylar'>\n"
            "<tr><th>Event ID</th><th>Tarih</th><th>Seviye</th><th>Kaynak</th><th>Açıklama</th></tr>\n"
            f"{satirlar}</table>\n")


def rapor_olustur(sistem, performans, guvenlik, ag, olaylar=None):
    tarih = datetime.now().strftime("%d.%m.%Y %H:%M")
    return (f"<!DOCTYPE html>\n<html lang='tr'><head><meta charset='utf-8'>"
            f"<title>Sistem Raporu</title><style>{CSS}</style></head><body>\n"
            f"<h1>Windows 11 System Health Checker Raporu</h1><p>Tarih: {tarih}</p>\n"
            + tablo_olustur("Sistem Bilgileri", sistem)
            + tablo_olustur("Performans", performans)
            + tablo_olustur("Güvenlik", guvenlik)
            + tablo_olustur("Ağ", ag)
            + olay_tablosu_olustur(olaylar)
            + "</body></html>")
