import os
import re
import streamlit as st
from typing import List

# ─── Sayfa Ayarları ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Shield AI — Tehdit Analizi",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Yerel Modüller ───────────────────────────────────────────────────────────
from config import PAGE_CSS
from models import Bulgu, model_yukle_veya_egit, metin_temizle
from analyzers import (
    url_analizi, karakter_analizi, sosyal_muhendislik_analizi,
    gonderici_analizi, eposta_baslik_analizi, url_gercek_kontrol, hibrit_risk
)
from database import kaydet, gecmis_getir, gecmis_temizle
from llm_service import llm_aciklama_uret
from ui_components import (
    verdict, bulgu_html, risk_ring_html, hero_html, sidebar_brand_html,
    verdict_box_html, meta_html, no_threat_html, empty_history_html
)

# CSS enjekte et
st.markdown(PAGE_CSS, unsafe_allow_html=True)

# ─── Hero ─────────────────────────────────────────────────────────────────────
st.markdown(hero_html(), unsafe_allow_html=True)

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(sidebar_brand_html(), unsafe_allow_html=True)

    st.markdown('<div class="section-label">Analiz Modu</div>', unsafe_allow_html=True)
    mod = st.radio("Analiz Modu", ["📱 SMS", "📧 E-posta"], label_visibility="collapsed")

    st.markdown("---")

    with st.expander("🔑 API Anahtarları"):
        gemini_key = st.text_input(
            "Gemini API Key", type="password",
            value=os.environ.get("GEMINI_API_KEY", ""),
            help="LLM yorumu için Google Gemini API anahtarı"
        )
        if gemini_key:
            os.environ["GEMINI_API_KEY"] = gemini_key

        gsb_key = st.text_input(
            "Google Safe Browsing", type="password",
            value=os.environ.get("GOOGLE_SAFE_BROWSING_API_KEY", ""),
            help="Gerçek zamanlı URL tehlike kontrolü"
        )
        if gsb_key:
            os.environ["GOOGLE_SAFE_BROWSING_API_KEY"] = gsb_key

    st.markdown("---")
    st.markdown('<div class="section-label">İstatistikler</div>', unsafe_allow_html=True)

    rows_all = gecmis_getir(200)
    if rows_all:
        total = len(rows_all)
        kritik_sayisi = sum(1 for r in rows_all if r[2] > 85)
        ort = sum(r[2] for r in rows_all) / total
        col_s1, col_s2 = st.columns(2)
        col_s1.markdown(
            f'<div class="stat-card"><div class="stat-num">{total}</div><div class="stat-lbl">Analiz</div></div>',
            unsafe_allow_html=True
        )
        col_s2.markdown(
            f'<div class="stat-card"><div class="stat-num" style="color:var(--red)">{kritik_sayisi}</div><div class="stat-lbl">Kritik</div></div>',
            unsafe_allow_html=True
        )
        st.markdown(
            f'<div class="stat-card" style="margin-top:.5rem"><div class="stat-num">%{ort:.0f}</div><div class="stat-lbl">Ort. Risk Skoru</div></div>',
            unsafe_allow_html=True
        )
    else:
        st.caption("Henüz analiz yapılmadı.")

    st.markdown("---")
    st.markdown(
        '<div style="font-size:.68rem;color:var(--txt-dim);text-align:center;font-family:var(--font-mono)">Shield AI · v4.0 · Gemini Edition</div>',
        unsafe_allow_html=True
    )

# ─── Tab Yapısı ───────────────────────────────────────────────────────────────
tab_analiz, tab_gecmis = st.tabs(["🔬  Analiz Merkezi", "📂  Analiz Geçmişi"])

# ══════════════════════════════════════════════════════════════════════════════
with tab_analiz:

    # ─── Analiz Bölümü ────────────────────────────────────────────────────────
    col_input, col_result = st.columns([3, 2], gap="large")

    with col_input:
        st.markdown('<div class="section-label">Mesaj Girdisi</div>', unsafe_allow_html=True)

        gonderici = eposta_baslik = ""
        if mod == "📱 SMS":
            gonderici = st.text_input("Gönderici", placeholder="+90555... veya GARANTI")
            user_input = st.text_area(
                "SMS İçeriği", height=180,
                placeholder="Hesabınızda şüpheli bir işlem tespit edildi. Hemen doğrulayın..."
            )
        else:
            gonderici = st.text_input("Gönderen Adresi", placeholder="noreply@garanti-bbva.net")
            eposta_baslik = st.text_area(
                "E-posta Başlıkları (opsiyonel)", height=55,
                placeholder="Authentication-Results: spf=fail dkim=fail ..."
            )
            user_input = st.text_area(
                "E-posta Gövdesi", height=150,
                placeholder="Sayın müşterimiz, hesabınız güvenlik nedeniyle askıya alınmıştır..."
            )

        st.markdown('<div style="height:.6rem"></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-label">Analiz Seçenekleri</div>', unsafe_allow_html=True)
        col_c1, col_c2 = st.columns(2)
        with col_c1:
            c_url = st.checkbox(
                "🌐 Gerçek zamanlı URL tarama",
                value=bool(os.environ.get("GOOGLE_SAFE_BROWSING_API_KEY", ""))
            )
        with col_c2:
            c_llm = st.checkbox(
                "🤖 Gemini AI yorumu",
                value=bool(os.environ.get("GEMINI_API_KEY", ""))
            )

        st.markdown('<div style="height:.4rem"></div>', unsafe_allow_html=True)
        analiz_btn = st.button("⚡  DERİN ANALİZİ BAŞLAT")

    with col_result:
        st.markdown('<div class="section-label">Risk Göstergesi</div>', unsafe_allow_html=True)
        st.markdown('<div class="risk-panel">', unsafe_allow_html=True)
        ring_ph = st.empty()
        verdict_ph = st.empty()
        meta_ph = st.empty()

        # Başlangıç boş hali
        ring_ph.markdown(risk_ring_html(0, "#1c2540", "var(--bg)"), unsafe_allow_html=True)
        verdict_ph.markdown("""
        <div style="text-align:center;padding:1rem 0;color:var(--txt-dim);font-size:.8rem;font-family:var(--font-mono)">
          Analiz bekleniyor...
        </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ─── Analiz Tetiklendi ────────────────────────────────────────────────────
    if analiz_btn:
        if not user_input.strip():
            st.error("⚠️ Lütfen analiz edilecek bir metin girin.")
        else:
            with st.spinner("Yapay zeka katmanları ve kural motoru çalışıyor..."):

                # ML Modeli
                vec, clf = model_yukle_veya_egit()
                v_in = vec.transform([metin_temizle(user_input)])
                try:
                    ai_prob = clf.predict_proba(v_in)[0][list(clf.classes_).index('Spam')] * 100
                except ValueError:
                    ai_prob = 50.0

                # Kural Motoru
                tum: List[Bulgu] = []
                tum += url_analizi(user_input)
                tum += karakter_analizi(user_input)
                tum += sosyal_muhendislik_analizi(user_input)
                tum += gonderici_analizi(gonderici, mod)
                if mod == "📧 E-posta":
                    tum += eposta_baslik_analizi(eposta_baslik)

                # Gerçek Zamanlı URL Tarama
                url_sonuclari = []
                if c_url:
                    for u in re.findall(r'(https?://[^\s]+)', user_input)[:3]:
                        res = url_gercek_kontrol(u)
                        url_sonuclari.append(res)
                        if res["tehlikeli"]:
                            tum.append(Bulgu(
                                "🚨 Google Safe Browsing: Tehlikeli URL",
                                f"Google'ın tehdit veritabanında listelendi: {res['sebep']}",
                                res["url"],
                                "Bu URL'ye KESİNLİKLE tıklamayın.",
                                "critical", 50
                            ))

                # Risk Skoru
                risk = hibrit_risk(ai_prob, tum, len(user_input.split()))
                durum, _renk, ikon, renk_hex, bg_hex = verdict(risk)
                tum.sort(key=lambda b: {"critical": 0, "high": 1, "medium": 2, "low": 3}.get(b.siddet, 4))
                kaydet(mod, gonderici, user_input, risk, durum, len(tum))

            # ── Sağ Kolon: Sonuç ─────────────────────────────────────────────
            with col_result:
                ring_ph.markdown(risk_ring_html(risk, renk_hex, bg_hex), unsafe_allow_html=True)
                verdict_ph.markdown(
                    verdict_box_html(ikon, durum, renk_hex, bg_hex, risk),
                    unsafe_allow_html=True
                )
                meta_ph.markdown(
                    meta_html(
                        ai_prob, len(tum),
                        sum(1 for b in tum if b.siddet == 'critical'),
                        sum(1 for b in tum if b.siddet == 'high'),
                        mod
                    ),
                    unsafe_allow_html=True
                )

            # ── Sol Kolon: Detaylar ───────────────────────────────────────────
            with col_input:
                st.markdown("---")

                # Gemini LLM Yorumu
                if c_llm:
                    with st.spinner("🤖 Gemini AI yorumu hazırlanıyor..."):
                        llm_text = llm_aciklama_uret(user_input, tum, risk)
                    if llm_text:
                        st.markdown(f"""
                        <div class="llm-panel">
                          <div class="llm-label">🤖 Gemini AI Analiz Yorumu</div>
                          <div class="llm-text">{llm_text}</div>
                        </div>
                        """, unsafe_allow_html=True)

                # URL Tarama Sonuçları
                if url_sonuclari:
                    st.markdown('<div class="section-label">URL Gerçek Zamanlı Sonuçlar</div>', unsafe_allow_html=True)
                    for us in url_sonuclari:
                        status_cls = "url-status-danger" if us["tehlikeli"] else "url-status-safe"
                        status_txt = "🚨 TEHLİKELİ" if us["tehlikeli"] else "✅ Temiz"
                        expanded_info = (
                            f' <span style="color:var(--txt-dim)">→ {us["expanded"]}</span>'
                            if us["expanded"] != us["url"] else ""
                        )
                        st.markdown(f"""
                        <div class="url-result">
                          <span class="{status_cls}">{status_txt}</span>
                          <span class="url-text">{us['url']}{expanded_info}</span>
                        </div>
                        """, unsafe_allow_html=True)

                # Tehdit Raporu
                st.markdown('<div class="section-label">Detaylı Tehdit Raporu</div>', unsafe_allow_html=True)
                if tum:
                    for b in tum:
                        st.markdown(bulgu_html(b), unsafe_allow_html=True)
                else:
                    st.markdown(no_threat_html(), unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
with tab_gecmis:
    st.markdown('<div class="section-label">Analiz Geçmişi</div>', unsafe_allow_html=True)
    rows = gecmis_getir(30)

    if rows:
        st.markdown("""
        <div class="hist-item" style="border-bottom:2px solid var(--border);padding-bottom:.5rem;margin-bottom:.3rem">
          <span style="font-size:.67rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--txt-dim)">Tarih</span>
          <span style="font-size:.67rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--txt-dim)">Mod</span>
          <span style="font-size:.67rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--txt-dim)">Risk</span>
          <span style="font-size:.67rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--txt-dim)">Önizleme</span>
        </div>
        """, unsafe_allow_html=True)

        for r in rows:
            tarih, mod_g, risk_g, durum_g, metin_g = r
            rc = "var(--red)" if risk_g > 85 else "var(--amber)" if risk_g > 55 else "var(--green)"
            icon = "🚨" if risk_g > 85 else "⚠️" if risk_g > 55 else "✅"
            st.markdown(f"""
            <div class="hist-item">
              <span class="hist-date">{tarih}</span>
              <span class="hist-mod">{mod_g.replace('📱 ', '').replace('📧 ', '')}</span>
              <span class="hist-risk" style="color:{rc}">{icon} %{risk_g:.0f}</span>
              <span class="hist-text">{metin_g}</span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")
        if st.button("🗑️ Geçmişi Temizle"):
            if gecmis_temizle():
                st.success("Geçmiş başarıyla temizlendi.")
                st.rerun()
            else:
                st.error("Temizleme başarısız.")
    else:
        st.markdown(empty_history_html(), unsafe_allow_html=True)