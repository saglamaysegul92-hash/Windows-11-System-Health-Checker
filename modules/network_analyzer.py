import socket

import psutil

from modules.system_info import powershell_calistir


def yerel_ip_bul():

    try:
        soket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        soket.connect(("8.8.8.8", 80))
        yerel_ip = soket.getsockname()[0]
        soket.close()
        return yerel_ip
    except OSError:
        return None


def internet_var_mi():
   
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3).close()
        return "Bağlı"
    except OSError:
        return "Bağlantı yok veya engelleniyor"


def ag_bilgilerini_al():
    yerel_ip = yerel_ip_bul()
    mac_adresi = "Alınamadı"
    arayuzler = {}


    for arayuz_adi, adresler in psutil.net_if_addrs().items():
        ipv4 = "-"
        mac = "-"
        for adres in adresler:
            if adres.family == socket.AF_INET:
                ipv4 = adres.address
            elif adres.family == psutil.AF_LINK:
                mac = adres.address
        arayuzler["Arayüz: " + arayuz_adi] = f"IP {ipv4} | MAC {mac}"
        if ipv4 == yerel_ip:
            mac_adresi = mac  

    gecit, hata = powershell_calistir("(Get-NetRoute -DestinationPrefix '0.0.0.0/0').NextHop")
    dns, dns_hata = powershell_calistir(
        "Get-DnsClientServerAddress -AddressFamily IPv4 | Where-Object { $_.ServerAddresses } | "
        'ForEach-Object { "$($_.InterfaceAlias): $($_.ServerAddresses -join \', \')" }')

    sonuclar = {
        "Yerel IP adresi": yerel_ip or "Alınamadı",
        "MAC adresi": mac_adresi,
        "İnternet bağlantısı": internet_var_mi(),
        "Varsayılan ağ geçidi": gecit.replace("\n", ", ") if gecit else "Alınamadı (" + hata + ")",
        "DNS sunucuları": dns.replace("\n", " | ") if dns else "Alınamadı (" + dns_hata + ")",
    }
    sonuclar.update(arayuzler)
    return sonuclar
