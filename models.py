import os
import re
import unicodedata
import pandas as pd
from dataclasses import dataclass
from typing import List
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import joblib


@dataclass
class Bulgu:
    baslik: str
    aciklama: str
    ornek: str
    oneri: str
    siddet: str
    risk_puani: int


def metin_temizle(metin: str) -> str:
    metin = metin.lower()
    metin = (metin.replace('ı', 'i').replace('ğ', 'g').replace('ü', 'u')
             .replace('ş', 's').replace('ö', 'o').replace('ç', 'c'))
    metin = unicodedata.normalize('NFKD', metin).encode('ascii', 'ignore').decode('utf-8')
    return re.sub(r'[^\w\s]', '', metin)


@st.cache_resource
def model_yukle_veya_egit():
    model_path = 'sms_model.pkl'
    vec_path = 'vectorizer.pkl'

    if os.path.exists(model_path) and os.path.exists(vec_path):
        return joblib.load(vec_path), joblib.load(model_path)

    df = pd.read_csv('TurkishSMSCollection.csv', sep=';').dropna(subset=['Message', 'GroupText'])
    vec = TfidfVectorizer(
        ngram_range=(1, 3),
        stop_words=['ve', 'bir', 'da', 'de', 'icin', 'ile', 'bu'],
        max_features=10000, min_df=2
    )
    X = vec.fit_transform(df['Message'].apply(metin_temizle))
    clf = RandomForestClassifier(n_estimators=250, class_weight='balanced', random_state=42)
    clf.fit(X, df['GroupText'])
    joblib.dump(clf, model_path)
    joblib.dump(vec, vec_path)
    return vec, clf