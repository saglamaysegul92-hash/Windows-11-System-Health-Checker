from modules.system_info import powershell_calistir


def durumu_yaziya_cevir(metin):
 
    if metin == "True":
        return "Açık"
    if metin == "False":
        return "Kapalı"
    return "Alınamadı" 


def guvenlik_bilgilerini_al():
    sonuclar = {}

    
    for ad, ozellik in (("Windows Defender", "AntivirusEnabled"),
                        ("Gerçek zamanlı koruma", "RealTimeProtectionEnabled")):
        cikti, hata = powershell_calistir(f"(Get-MpComputerStatus).{ozellik}")
        sonuclar[ad] = durumu_yaziya_cevir(cikti) if cikti else "Alınamadı (" + hata + ")"

    
    cikti, hata = powershell_calistir(
        'Get-NetFirewallProfile | ForEach-Object { "$($_.Name)=$($_.Enabled)" }')
    if cikti is None:
        sonuclar["Windows Firewall"] = "Alınamadı (" + hata + ")"
    else:
        for satir in cikti.splitlines():
            profil_adi, durum = satir.strip().split("=")
            sonuclar["Firewall - " + profil_adi] = durumu_yaziya_cevir(durum)


    cikti, hata = powershell_calistir("(Get-Service wuauserv).Status")
    if cikti is None:
        sonuclar["Windows Update servisi"] = "Alınamadı (" + hata + ")"
    elif cikti == "Running":
        sonuclar["Windows Update servisi"] = "Çalışıyor"
    else:
        sonuclar["Windows Update servisi"] = "Çalışmıyor (" + cikti + ")"

    cikti, hata = powershell_calistir(
        "Get-LocalGroupMember -SID S-1-5-32-544 | ForEach-Object { $_.Name }")
    if cikti is None:
        sonuclar["Yönetici hesapları"] = "Alınamadı (" + hata + ")"
    else:
        sonuclar["Yönetici hesapları"] = ", ".join(cikti.splitlines())
    return sonuclar
