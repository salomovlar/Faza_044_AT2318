#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
BookWorld CGI Script - Sehrli Kitoblar Dunyosi
CGI (Common Gateway Interface) versiyasi
"""

import sys
import json
from datetime import datetime

# CGI header
print("Content-Type: text/html; charset=utf-8\n")
print()

# Kitoblar ma'lumotlari (CGI uchun statik)
books = [
    {"title": "Sehrli Olam", "author": "A. Karimov", "emoji": "📘", "gradient_start": "#1e3c72", "gradient_end": "#2a5298"},
    {"title": "Yulduzli Tun", "author": "M. Tursunov", "emoji": "📗", "gradient_start": "#2d5016", "gradient_end": "#3e7c24"},
    {"title": "Yomg'ir Hikoyasi", "author": "N. Rahimov", "emoji": "📕", "gradient_start": "#6b2737", "gradient_end": "#8b3a4e"},
    {"title": "Chaqmoq Nurida", "author": "F. Yusupov", "emoji": "📙", "gradient_start": "#f39c12", "gradient_end": "#e67e22"},
    {"title": "Bulutli Osmon", "author": "Z. To'rayev", "emoji": "📓", "gradient_start": "#5b6c8a", "gradient_end": "#7b8fab"},
    {"title": "Kitob Sehrgarlari", "author": "Sh. Karimova", "emoji": "📔", "gradient_start": "#6c3483", "gradient_end": "#8e44ad"},
]

stats = [
    {"icon": "📚", "value": 12500, "label": "Kitoblar Soni"},
    {"icon": "👥", "value": 8500, "label": "Baxtli Mijozlar"},
    {"icon": "📖", "value": 3400, "label": "Sotilgan Kitoblar"},
    {"icon": "⭐", "value": 98, "label": "Mamnunlik Foizi"},
    {"icon": "🌍", "value": 45, "label": "Davlatlarga Yetkazilgan"},
    {"icon": "✍️", "value": 1200, "label": "Mualliflar Bilan Hamkorlik"},
]

# HTML chiqarish
html = f"""<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BookWorld CGI - Sehrli Kitoblar Dunyosi</title>
    <link href="https://fonts.googleapis.com/css2?family=MedievalSharp&family=Cinzel:wght@400;700&family=Georgia:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Georgia', serif;
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 50%, #2c3e50 100%);
            color: #f5e6d3;
            overflow-x: hidden;
            min-height: 100vh;
        }}
        .sky {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(180deg, #3a506b 0%, #5c7a9a 20%, #7b9bb5 40%, #9bb8cc 60%, #b8cddc 80%, #8a9ea8 100%);
            z-index: -3;
        }}
        .clouds {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -2;
            overflow: hidden;
        }}
        .cloud {{
            position: absolute;
            background: transparent;
            border-radius: 50%;
            animation: floatCloud linear infinite;
            box-shadow: -20px -20px 40px rgba(200, 215, 230, 0.6), -40px -10px 60px rgba(190, 205, 220, 0.5);
        }}
        .cloud1 {{ width: 300px; height: 100px; top: 8%; animation-duration: 90s; }}
        .cloud2 {{ width: 400px; height: 120px; top: 18%; animation-duration: 120s; animation-delay: -30s; }}
        .cloud3 {{ width: 350px; height: 110px; top: 12%; animation-duration: 100s; animation-delay: -50s; }}
        @keyframes floatCloud {{
            0% {{ transform: translateX(-500px); }}
            100% {{ transform: translateX(100vw); }}
        }}
        header {{
            text-align: center;
            padding: 60px 20px 40px;
        }}
        .main-title {{
            font-family: 'MedievalSharp', cursive;
            font-size: 4em;
            color: #ffd700;
            text-shadow: 3px 3px 6px rgba(0, 0, 0, 0.7);
            margin-bottom: 20px;
        }}
        .subtitle {{
            font-size: 1.5em;
            color: #e8d5b7;
            font-style: italic;
        }}
        nav {{
            background: rgba(44, 62, 80, 0.8);
            padding: 15px;
            text-align: center;
        }}
        nav a {{
            color: #ffd700;
            text-decoration: none;
            margin: 0 20px;
            font-family: 'Cinzel', serif;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 40px 20px;
        }}
        .story-section {{
            background: rgba(44, 62, 80, 0.6);
            border: 2px solid rgba(255, 215, 0, 0.3);
            border-radius: 15px;
            padding: 40px;
            margin-bottom: 40px;
        }}
        .story-section h2 {{
            font-family: 'MedievalSharp', cursive;
            color: #ffd700;
            font-size: 2.5em;
            text-align: center;
            margin-bottom: 20px;
        }}
        .story-section p {{
            font-size: 1.2em;
            line-height: 2;
            color: #e8d5b7;
            text-indent: 40px;
            margin-bottom: 15px;
        }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 30px;
            margin-top: 30px;
        }}
        .stat-card {{
            background: rgba(52, 73, 94, 0.6);
            border: 2px solid rgba(255, 215, 0, 0.3);
            border-radius: 15px;
            padding: 30px;
            text-align: center;
        }}
        .stat-icon {{ font-size: 3em; margin-bottom: 15px; }}
        .stat-number {{
            font-family: 'MedievalSharp', cursive;
            font-size: 3em;
            color: #ffd700;
        }}
        .stat-label {{ font-size: 1.2em; color: #e8d5b7; }}
        .books-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            gap: 25px;
            margin-top: 30px;
        }}
        .book-card {{
            background: rgba(52, 73, 94, 0.6);
            border: 1px solid rgba(255, 215, 0, 0.3);
            border-radius: 10px;
            padding: 20px;
            text-align: center;
        }}
        .book-cover {{
            width: 140px;
            height: 190px;
            margin: 0 auto 15px;
            border-radius: 3px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 3em;
            box-shadow: -5px 5px 15px rgba(0, 0, 0, 0.4);
        }}
        .book-title {{ color: #ffd700; font-size: 1.1em; margin-bottom: 5px; }}
        .book-author {{ color: #bdc3c7; font-size: 0.9em; font-style: italic; }}
        footer {{
            background: rgba(44, 62, 80, 0.9);
            border-top: 2px solid rgba(255, 215, 0, 0.3);
            padding: 40px 20px;
            text-align: center;
            margin-top: 60px;
        }}
        footer p {{ color: #e8d5b7; font-size: 1.1em; }}
        .cgi-info {{
            background: rgba(255, 215, 0, 0.1);
            border: 1px solid rgba(255, 215, 0, 0.3);
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
            text-align: center;
        }}
        @media (max-width: 768px) {{
            .main-title {{ font-size: 2.5em; }}
        }}
    </style>
</head>
<body>
    <div class="sky"></div>
    <div class="clouds">
        <div class="cloud cloud1"></div>
        <div class="cloud cloud2"></div>
        <div class="cloud cloud3"></div>
    </div>

    <header>
        <h1 class="main-title">✨ BookWorld (CGI) ✨</h1>
        <p class="subtitle">Sehrli Kitoblar Dunyosi - CGI Versiyasi</p>
    </header>

    <div class="cgi-info">
        <p>📡 Bu sahifa CGI (Common Gateway Interface) orqali generatsiya qilindi</p>
        <p>🕐 Generatsiya vaqti: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p>🐍 Python versiyasi: {sys.version.split()[0]}</p>
    </div>

    <nav>
        <a href="#home">Bosh Sahifa</a>
        <a href="#books">Kitoblar</a>
        <a href="#stats">Statistika</a>
        <a href="/">Django Versiyasi</a>
    </nav>

    <div class="container">
        <section class="story-section" id="home">
            <h2>📖 Sirli Hikoya</h2>
            <p>Uzoq zamonlarning birida, bulutli osmon ostida, mayin yomg'ir yog'ayotgan bir shaharda "BookWorld" nomli sehrli kitob do'koni o'z eshiklarini ochdi...</p>
            <p>Bu CGI versiyasi - ma'lumotlar statik tarzda skript ichida saqlangan va har safar so'rov kelganda Python orqali HTML generatsiya qilinadi.</p>
        </section>

        <section class="stats-section" id="stats">
            <h2>📊 Sehrli Statistika</h2>
            <div class="stats-grid">
"""

for stat in stats:
    html += f"""
                <div class="stat-card">
                    <div class="stat-icon">{stat['icon']}</div>
                    <div class="stat-number">{stat['value']:,}</div>
                    <div class="stat-label">{stat['label']}</div>
                </div>
"""

html += """
            </div>
        </section>

        <section class="books-section" id="books">
            <h2>📚 Mashhur Kitoblar</h2>
            <div class="books-grid">
"""

for book in books:
    html += f"""
                <div class="book-card">
                    <div class="book-cover" style="background: linear-gradient(135deg, {book['gradient_start']}, {book['gradient_end']});">{book['emoji']}</div>
                    <div class="book-title">{book['title']}</div>
                    <div class="book-author">{book['author']}</div>
                </div>
"""

html += """
            </div>
        </section>
    </div>

    <footer>
        <p>✨ BookWorld - Bilim Sehri Uyida (CGI) ✨</p>
        <p style="margin-top: 15px;">📧 Email: info@bookworld.uz | 📞 Tel: +998 90 123 45 67</p>
        <p style="margin-top: 10px; font-size: 0.9em;">© 2026 BookWorld. Barcha huquqlar himoyalangan.</p>
    </footer>
</body>
</html>
"""

print(html)
