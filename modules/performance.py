import os

import psutil

GB = 1024**3


def performans_bilgilerini_al():
    cpu_kullanim_orani = psutil.cpu_percent(interval=1)  
    ram_bilgileri = psutil.virtual_memory()

    sistem_surucusu = os.environ.get("SystemDrive", "") + os.sep
    disk_bilgileri = psutil.disk_usage(sistem_surucusu)

    return {
        "CPU kullanımı (%)": cpu_kullanim_orani,
        "RAM kullanımı (%)": ram_bilgileri.percent,
        "Toplam RAM (GB)": round(ram_bilgileri.total / GB, 1),
        "Kullanılabilir RAM (GB)": round(ram_bilgileri.available / GB, 1),
        "Disk kapasitesi (GB)": round(disk_bilgileri.total / GB, 1),
        "Boş disk alanı (GB)": round(disk_bilgileri.free / GB, 1),
        "Disk doluluk oranı (%)": disk_bilgileri.percent,
    }
