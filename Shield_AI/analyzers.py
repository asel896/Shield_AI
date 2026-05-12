import re
import requests
import os
from typing import List
from models import Bulgu, metin_temizle


# ─── URL Analizi ──────────────────────────────────────────────────────────────
def url_analizi(metin: str) -> List[Bulgu]:
    bulgular = []
    urls = re.findall(r'(https?://[^\s]+|www\.[^\s]+)', metin, re.IGNORECASE)
    if not urls:
        return bulgular

    shorteners = ['bit.ly', 'tinyurl', 't.co', 'goo.gl', 'ow.ly', 'rebrand.ly',
                  'short.io', 'tiny.cc', 'is.gd', 'buff.ly', 'cutt.ly']
    tehlikeli = [u for u in urls if any(s in u.lower() for s in shorteners)]

    if tehlikeli:
        bulgular.append(Bulgu(
            "🔗 Kısaltılmış URL / Gizli Hedef",
            "Kısaltılmış URL'ler gerçek hedefi gizler; phishing ve zararlı site riski son derece yüksektir.",
            f"Tespit: {tehlikeli[0]}",
            "Bu linklere KESİNLİKLE tıklamayın.",
            "critical", 40
        ))

    http_urls = [u for u in urls if u.startswith('http://')]
    if http_urls:
        bulgular.append(Bulgu(
            "⚠️ Şifresiz HTTP Bağlantısı",
            "http:// protokolü veri şifrelemesi yapmaz; trafiğiniz dinlenebilir.",
            http_urls[0],
            "Kişisel bilgilerinizi HTTP sitelerine girmeyin.",
            "high", 25
        ))

    if urls and not tehlikeli and not http_urls:
        bulgular.append(Bulgu(
            "🔗 Dış Bağlantı Tespit Edildi",
            "Mesajda URL var; alan adını dikkatlice kontrol edin.",
            urls[0],
            "Tıklamadan önce URL'nin gerçek kuruma ait olduğunu doğrulayın.",
            "medium", 15
        ))

    return bulgular


# ─── Karakter Analizi ─────────────────────────────────────────────────────────
def karakter_analizi(metin: str) -> List[Bulgu]:
    bulgular = []

    supheli = [c for c in metin if ord(c) > 127 and c not in "ğüşıöçĞÜŞİÖÇ"]
    if supheli:
        bulgular.append(Bulgu(
            "🔡 Unicode Karakter Sahteciliği",
            "Standart dışı karakterler spam filtrelerini kandırmak ve meşru görünmek için kullanılır.",
            f"Şüpheli karakterler: {''.join(set(supheli[:6]))}",
            "Bu tür mesajlar resmi kurumlardan gelmez.",
            "critical", 30
        ))

    buyuk = sum(1 for c in metin if c.isupper())
    if len(metin) > 20 and buyuk / max(len(metin), 1) > 0.4:
        bulgular.append(Bulgu(
            "📢 Aşırı Büyük Harf Kullanımı",
            f"Metnin %{int(buyuk / len(metin) * 100)}'i büyük harf — yapay aciliyet ve panik yaratma tekniği.",
            f"Büyük harf oranı: %{int(buyuk / len(metin) * 100)}",
            "Paniklemeden duraksayın; resmi kanalı arayın.",
            "medium", 15
        ))

    return bulgular


# ─── Sosyal Mühendislik Analizi ───────────────────────────────────────────────
def sosyal_muhendislik_analizi(metin: str) -> List[Bulgu]:
    bulgular = []
    ml = metin_temizle(metin)

    aciliyet = {
        'son gun': ('critical', 25), 'hemen tikla': ('critical', 25),
        'simdi basvur': ('high', 20), 'suresi doluyor': ('high', 20),
        'derhal': ('high', 15), 'acil': ('high', 15)
    }
    for k, (s, p) in aciliyet.items():
        if k in ml:
            bulgular.append(Bulgu(
                "⏰ Yapay Aciliyet / Zaman Baskısı",
                f"'{k.upper()}' ifadesi kullanıcıyı düşünmeden hareket ettirmeye zorlar.",
                f"Tespit: '{k}'",
                "Kurumun resmi hattını arayın.",
                s, p
            ))
            break

    odul = {
        'kazandiniz': ('critical', 30), 'hediye': ('high', 20),
        'ucretsiz': ('high', 20), 'cekilis': ('high', 25)
    }
    for k, (s, p) in odul.items():
        if k in ml:
            bulgular.append(Bulgu(
                "🎁 Sahte Ödül / Kazanç Tuzağı",
                f"'{k.upper()}' — dolandırıcılar sahte ödül haberleriyle kişisel bilgi toplar.",
                f"Tetikleyici kelime: '{k}'",
                "Katılmadığınız çekilişten ödül kazanamazsınız. Silin.",
                s, p
            ))
            break

    finans = {
        'hesabiniz bloke': ('critical', 35), 'icra': ('critical', 35),
        'bilgilerinizi guncelleyin': ('critical', 40), 'sifrenizi girin': ('critical', 45),
        'kartiniz iptal': ('critical', 35), 'dogrulama kodu': ('high', 30)
    }
    for k, (s, p) in finans.items():
        if k in ml:
            bulgular.append(Bulgu(
                "🏦 Finansal Tehdit / Kimlik Avı",
                f"'{k.upper()}' — bankalar SMS ile şifre veya OTP ASLA talep etmez.",
                f"Tespit edilen kalıp: '{k}'",
                "Bankanızı doğrudan arayın.",
                s, p
            ))
            break

    return bulgular


# ─── Gönderici Analizi ────────────────────────────────────────────────────────
def gonderici_analizi(gonderici: str, mod: str) -> List[Bulgu]:
    bulgular = []
    if not gonderici:
        return bulgular

    if mod == "📱 SMS":
        if re.search(r'^\+(?!90)', gonderici):
            bulgular.append(Bulgu(
                "📞 Yurt Dışı Numara",
                "Türk kurumları yurt dışı numaradan SMS göndermez.",
                f"Numara: {gonderici}",
                "Yurt dışı numaralı tanımadığınız SMS'lere itibar etmeyin.",
                "high", 20
            ))

    elif mod == "📧 E-posta":
        dm = re.search(r'@([\w\.-]+)', gonderici)
        if dm:
            domain = dm.group(1).lower()
            ucretsiz = ['gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'yandex.com']
            if any(domain == u for u in ucretsiz):
                bulgular.append(Bulgu(
                    "📧 Ücretsiz Servis ile Resmi Kimlik Taklidi",
                    f"'{domain}' ücretsiz servis. Kurumlar kurumsal domain kullanır.",
                    f"Gönderen: {gonderici}",
                    "Bu e-postanın göndericisine kesinlikle güvenmeyin.",
                    "critical", 40
                ))
            for k in ['garantibbva', 'isbank', 'ziraat', 'akbank', 'vakifbank', 'ptt', 'btk']:
                if k in domain and not (domain.endswith('.com.tr') or domain.endswith('.gov.tr')):
                    bulgular.append(Bulgu(
                        "🎭 Domain Sahteciliği (Typosquatting)",
                        f"'{domain}' bilinen kurumu taklit ediyor ama resmi uzantıya sahip değil.",
                        f"Şüpheli domain: {domain}",
                        "Kurumun resmi sitesini tarayıcıya elle yazın.",
                        "critical", 45
                    ))
                    break

    return bulgular


# ─── E-posta Başlık Analizi ───────────────────────────────────────────────────
def eposta_baslik_analizi(basliklar: str) -> List[Bulgu]:
    bulgular = []
    for p in ['spf=fail', 'dkim=fail', 'dmarc=fail']:
        if p in basliklar.lower():
            bulgular.append(Bulgu(
                f"🔐 {p.upper()} Doğrulama Başarısız",
                "E-postanın iddia edilen sunucudan GELMEDİĞİNİ gösterir — gönderici sahte olabilir.",
                f"Header: '{p}'",
                "Bu e-posta doğrulanamamıştır. İşlem yapmayın.",
                "critical", 50
            ))
    return bulgular


# ─── Gerçek Zamanlı URL Kontrolü ─────────────────────────────────────────────
def url_gercek_kontrol(url: str) -> dict:
    sonuc = {"url": url, "expanded": url, "tehlikeli": False, "sebep": ""}

    shorteners = ['bit.ly', 'tinyurl', 't.co', 'goo.gl', 'ow.ly', 'rebrand.ly',
                  'short.io', 'tiny.cc', 'is.gd', 'buff.ly', 'cutt.ly']
    if any(s in url for s in shorteners):
        try:
            r = requests.head(url, allow_redirects=True, timeout=5)
            sonuc["expanded"] = r.url
        except Exception:
            sonuc["expanded"] = "Genişletilemedi"

    gsb_key = os.environ.get("GOOGLE_SAFE_BROWSING_API_KEY", "")
    if gsb_key:
        try:
            payload = {
                "client": {"clientId": "proshield", "clientVersion": "3.0"},
                "threatInfo": {
                    "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE"],
                    "platformTypes": ["ANY_PLATFORM"],
                    "threatEntryTypes": ["URL"],
                    "threatEntries": [{"url": sonuc["expanded"]}]
                }
            }
            resp = requests.post(
                f"https://safebrowsing.googleapis.com/v4/threatMatches:find?key={gsb_key}",
                json=payload, timeout=5
            )
            data = resp.json()
            if data.get("matches"):
                sonuc["tehlikeli"] = True
                sonuc["sebep"] = data["matches"][0].get("threatType", "Bilinmeyen")
        except Exception:
            pass

    return sonuc


# ─── Risk Hesaplama ───────────────────────────────────────────────────────────
def hibrit_risk(ai_prob: float, bulgular: List[Bulgu], uzunluk: int) -> float:
    teknik = sum(b.risk_puani for b in bulgular)
    ag = 0.6 if uzunluk > 3 else 0.3
    return min(100.0, (ai_prob * ag) + teknik)