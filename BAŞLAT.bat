@echo off
title Shield AI - Kurulum ve Baslatma
color 0A

echo.
echo  ================================
echo   Shield AI - Baslatiliyor...
echo  ================================
echo.

py -m pip show streamlit >nul 2>&1
if %errorlevel% neq 0 (
    echo  Kutuphaneler kuruluyor, lutfen bekleyin...
    py -m pip install streamlit scikit-learn pandas joblib requests anthropic
    echo.
    echo  Kurulum tamamlandi!
    echo.
)

echo  Uygulama baslatiliyor...
:: 'start' komutunu sildik, streamlit otomatik acacak.
py -m streamlit run app.py
pause