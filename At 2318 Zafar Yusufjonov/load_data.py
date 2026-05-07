from books.models import Book, Statistic

# Kitoblarni qo'shish
books_data = [
    {'title': 'Sehrli Olam', 'author': 'A. Karimov', 'emoji': '📘', 'gradient_start': '#1e3c72', 'gradient_end': '#2a5298'},
    {'title': 'Yulduzli Tun', 'author': 'M. Tursunov', 'emoji': '📗', 'gradient_start': '#2d5016', 'gradient_end': '#3e7c24'},
    {'title': 'Yomg\'ir Hikoyasi', 'author': 'N. Rahimov', 'emoji': '📕', 'gradient_start': '#6b2737', 'gradient_end': '#8b3a4e'},
    {'title': 'Chaqmoq Nurida', 'author': 'F. Yusupov', 'emoji': '📙', 'gradient_start': '#f39c12', 'gradient_end': '#e67e22'},
    {'title': 'Bulutli Osmon', 'author': 'Z. To\'rayev', 'emoji': '📓', 'gradient_start': '#5b6c8a', 'gradient_end': '#7b8fab'},
    {'title': 'Kitob Sehrgarlari', 'author': 'Sh. Karimova', 'emoji': '📔', 'gradient_start': '#6c3483', 'gradient_end': '#8e44ad'},
]

for book in books_data:
    Book.objects.create(**book)

# Statistikalar qo'shish
stats_data = [
    {'icon': '📚', 'value': 12500, 'label': 'Kitoblar Soni', 'order': 1},
    {'icon': '👥', 'value': 8500, 'label': 'Baxtli Mijozlar', 'order': 2},
    {'icon': '📖', 'value': 3400, 'label': 'Sotilgan Kitoblar', 'order': 3},
    {'icon': '⭐', 'value': 98, 'label': 'Mamnunlik Foizi', 'order': 4},
    {'icon': '🌍', 'value': 45, 'label': 'Davlatlarga Yetkazilgan', 'order': 5},
    {'icon': '✍️', 'value': 1200, 'label': 'Mualliflar Bilan Hamkorlik', 'order': 6},
]

for stat in stats_data:
    Statistic.objects.create(**stat)

print('Ma\'lumotlar muvaffaqiyatli yuklandi!')
