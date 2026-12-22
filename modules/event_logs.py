from modules.system_info import powershell_calistir

TUR_ADLARI = {"2": "Hata", "3": "Uyarı"}


son_sonuclar = None


def olaylari_al():
  
    komut = ("Get-WinEvent -FilterHashtable @{LogName='System','Application';Level=2,3} "
             "-MaxEvents 100 | ForEach-Object { "
             '"$($_.TimeCreated.ToString(\'yyyy-MM-dd HH:mm:ss\'))|$($_.Level)|$($_.Id)|$($_.ProviderName)|'
 
             '$($_.Message -replace \'\\s+\', \' \')" }')
    cikti, hata = powershell_calistir(komut)
    if cikti is None:
        return None, hata

    olaylar = []
    for satir in cikti.split("\n"):
 
        tarih, seviye, olay_id, kaynak, aciklama = satir.split("|", 4)
        olaylar.append([tarih, TUR_ADLARI.get(seviye, "Diğer"), olay_id, kaynak, aciklama])
    return olaylar, None
