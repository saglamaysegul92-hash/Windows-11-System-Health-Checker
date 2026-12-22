import platform
import subprocess
import time
from datetime import timedelta

import psutil


def powershell_calistir(komut):
   
    tam_komut = "[Console]::OutputEncoding=[Text.Encoding]::UTF8; " + komut
    try:
        sonuc = subprocess.run(["powershell", "-NoProfile", "-Command", tam_komut],
                               capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=40)
    except (OSError, subprocess.TimeoutExpired):
        return None, "PowerShell çalıştırılamadı"
    if sonuc.returncode != 0 or not sonuc.stdout.strip():
        return None, "Komut sonuç vermedi (yönetici izni gerekebilir)"
    return sonuc.stdout.strip(), None


def sistem_bilgilerini_al():
   
    yapi_numarasi = platform.version().split(".")[-1]
    if platform.system() == "Windows" and yapi_numarasi.isdigit() and int(yapi_numarasi) >= 22000:
        windows_surumu = "Windows 11 (yapı " + yapi_numarasi + ")"
    else:
        windows_surumu = platform.system() + " " + platform.release()

    islemci_adi, hata = powershell_calistir("(Get-CimInstance Win32_Processor).Name")
    if islemci_adi is None:
        islemci_adi = "Alınamadı (" + hata + ")"

    toplam_ram_gb = psutil.virtual_memory().total / 1024**3
    calisma_suresi = timedelta(seconds=int(time.time() - psutil.boot_time()))
    return {
        "Windows sürümü": windows_surumu,
        "Bilgisayar adı": platform.node(),
        "İşlemci": islemci_adi,
        "RAM kapasitesi": f"{toplam_ram_gb:.1f} GB",
        "Sistem mimarisi": platform.machine(),
        "Çalışma süresi": str(calisma_suresi),
    }
