from models import Bulgu


def verdict(risk: float):
    if risk > 85:
        return "KRİTİK TEHLİKE", "critical", "🚨", "var(--red)", "var(--red-soft)"
    elif risk > 55:
        return "ŞÜPHELİ İÇERİK", "warning", "⚠️", "var(--amber)", "var(--amber-soft)"
    elif risk > 30:
        return "DÜŞÜK RİSKLİ", "caution", "⚡", "#ffdd59", "rgba(255,221,89,.08)"
    else:
        return "GÜVENLİ", "safe", "✅", "var(--green)", "var(--green-soft)"


def siddet_badge(s: str) -> str:
    labels = {"critical": "KRİTİK", "high": "YÜKSEK", "medium": "ORTA", "low": "DÜŞÜK"}
    return labels.get(s, s.upper())


def bulgu_html(b: Bulgu) -> str:
    css_cls = {"critical": "bc-critical", "high": "bc-high", "medium": "bc-medium", "low": "bc-low"}.get(b.siddet, "bc-low")
    badge_cls = f"badge-{b.siddet}"
    return f"""
    <div class="bulgu-card {css_cls}">
      <div class="bulgu-score">+{b.risk_puani} puan</div>
      <div class="bulgu-header">
        <div class="bulgu-title">{b.baslik}</div>
        <div class="bulgu-badge {badge_cls}">{siddet_badge(b.siddet)}</div>
      </div>
      <div class="bulgu-desc">{b.aciklama}</div>
      <div class="bulgu-evidence">📌 {b.ornek}</div>
      <div class="bulgu-tip">💡 {b.oneri}</div>
    </div>
    """


def risk_ring_html(risk: float, renk_hex: str, _bg_hex: str) -> str:
    pct = min(int(risk), 100)
    r = 54
    circ = 2 * 3.14159 * r
    dash = circ * pct / 100
    return f"""
    <div style="text-align:center;margin:1rem 0;">
      <div style="position:relative;display:inline-block;width:130px;height:130px;">
        <svg width="130" height="130" style="transform:rotate(-90deg)">
          <circle cx="65" cy="65" r="{r}" fill="none" stroke="rgba(255,255,255,.06)" stroke-width="10"/>
          <circle cx="65" cy="65" r="{r}" fill="none" stroke="{renk_hex}" stroke-width="10"
                  stroke-dasharray="{dash:.1f} {circ:.1f}" stroke-linecap="round"
                  style="transition:stroke-dasharray .6s cubic-bezier(.4,0,.2,1)"/>
        </svg>
        <div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;">
          <div class="risk-pct" style="color:{renk_hex}">{pct}</div>
          <div class="risk-label">Risk %</div>
        </div>
      </div>
    </div>
    """


def hero_html() -> str:
    return """
    <div class="hero">
      <div class="hero-badge">Canlı</div>
      <h1>Shield <span>AI</span></h1>
      <p>// Gerçek zamanlı SMS · E-posta · URL tehdit analizi</p>
      <div class="hero-pills">
        <span class="pill">AI + Kural Motoru</span>
        <span class="pill">URL Tarama</span>
        <span class="pill">Gemini LLM Yorum</span>
        <span class="pill">Geçmiş & İstatistik</span>
      </div>
    </div>
    """


def sidebar_brand_html() -> str:
    return """
    <div class="sidebar-brand">
      <div class="sidebar-brand-icon">🛡️</div>
      <div>
        <div class="sidebar-brand-name">Shield AI</div>
        <div class="sidebar-brand-ver">v4.0 · Gemini Edition</div>
      </div>
    </div>
    """


def verdict_box_html(ikon: str, durum: str, renk_hex: str, bg_hex: str, risk: float) -> str:
    return f"""
    <div style="background:{bg_hex};border:1px solid {renk_hex};border-radius:12px;
                padding:1rem 1.2rem;margin:.6rem 0;text-align:center;">
      <div style="font-size:1.5rem">{ikon}</div>
      <div style="font-weight:800;font-size:.95rem;color:{renk_hex};margin:.3rem 0">{durum}</div>
      <div style="font-family:var(--font-mono);font-size:.72rem;color:var(--txt-dim)">Risk Skoru: %{risk:.1f}</div>
    </div>
    """


def meta_html(ai_prob: float, bulgu_sayisi: int, kritik: int, yuksek: int, mod: str) -> str:
    return f"""
    <div style="margin-top:.8rem">
      <div class="meta-row">
        <span class="meta-key">AI Spam Olasılığı</span>
        <span class="meta-val" style="color:var(--accent)">%{ai_prob:.1f}</span>
      </div>
      <div class="meta-row">
        <span class="meta-key">Toplam Bulgu</span>
        <span class="meta-val">{bulgu_sayisi}</span>
      </div>
      <div class="meta-row">
        <span class="meta-key">Kritik Uyarı</span>
        <span class="meta-val" style="color:var(--red)">{kritik}</span>
      </div>
      <div class="meta-row">
        <span class="meta-key">Yüksek Uyarı</span>
        <span class="meta-val" style="color:var(--amber)">{yuksek}</span>
      </div>
      <div class="meta-row">
        <span class="meta-key">Analiz Modu</span>
        <span class="meta-val" style="font-size:.7rem">{mod}</span>
      </div>
    </div>
    """


def url_checker_box_html() -> str:
    return """<div class="url-checker-title">🌐 Hızlı URL Güvenlik Kontrolü</div>"""


def no_threat_html() -> str:
    return """
    <div style="background:var(--green-soft);border:1px solid rgba(46,213,115,.2);
                border-radius:12px;padding:1.2rem 1.5rem;text-align:center;">
      <div style="font-size:1.4rem;margin-bottom:.4rem">✅</div>
      <div style="font-weight:700;color:var(--green)">Tehdit Tespit Edilmedi</div>
      <div style="font-size:.78rem;color:var(--txt-dim);margin-top:.3rem">
        Hiçbir tehdit göstergesi bulunamadı. Yine de dikkatli olun.
      </div>
    </div>
    """


def empty_history_html() -> str:
    return """
    <div style="text-align:center;padding:3rem 1rem;color:var(--txt-dim);">
      <div style="font-size:2.5rem;margin-bottom:.8rem">📂</div>
      <div style="font-weight:700;margin-bottom:.4rem">Geçmiş Boş</div>
      <div style="font-size:.8rem;font-family:var(--font-mono)">İlk analizinizi yapın.</div>
    </div>
    """