import os
from typing import List
from models import Bulgu

_MODEL = "gemini-2.5-flash"


def llm_aciklama_uret(metin: str, bulgular: List[Bulgu], risk: float) -> str:
    """Gemini 2.5 Flash kullanarak tehdit analizi yorumu üretir."""
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if not api_key:
        return "⚠️ Gemini API anahtarı girilmemiş. Sidebar → API Anahtarları bölümünden ekleyebilirsiniz."

    try:
        import google.generativeai as genai
    except ImportError:
        return "⚠️ google-generativeai paketi kurulu değil. Terminalde: pip install google-generativeai"

    bulgu_ozet = "\n".join(
        [f"- {b.baslik}: {b.aciklama}" for b in bulgular]
    ) or "Belirgin tehdit tespit edilmedi."

    prompt = (
        f'Mesaj: "{metin[:300]}"\n'
        f'Risk Skoru: %{risk:.0f}\n'
        f'Tehditler:\n{bulgu_ozet}\n\n'
        "Bu sonuçları teknik bilgisi olmayan bir kullanıcıya 3-4 cümleyle sade Türkçe ile açıkla. "
        "Neyin tehlikeli olduğunu, saldırganın amacını ve ne yapılması gerektiğini belirt. "
        "Markdown veya liste kullanma, düz paragraf yaz."
    )

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(_MODEL)
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        err_str = str(e)

        if "429" in err_str or "quota" in err_str.lower() or "RESOURCE_EXHAUSTED" in err_str:
            return (
                "⏳ Gemini ücretsiz günlük kota limitine ulaşıldı. "
                "Limit gece yarısı (Pasifik saati) sıfırlanır — birkaç saat sonra tekrar deneyin. "
                "Limitsiz kullanım için ai.google.dev adresinden ücretli plana geçebilirsiniz."
            )

        if "API_KEY" in err_str or "api key" in err_str.lower() or "401" in err_str:
            return "⚠️ Geçersiz Gemini API anahtarı. Lütfen ai.google.dev adresinden anahtarınızı kontrol edin."

        if "404" in err_str or "not found" in err_str.lower():
            return (
                f"⚠️ '{_MODEL}' modeli bulunamadı. "
                "API anahtarınızın bu modele erişimi olduğunu ai.google.dev'den kontrol edin."
            )

        return f"⚠️ Gemini bağlantı hatası: {e}"