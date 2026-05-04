import json
import os
import sys
from datetime import datetime

login_cehd = 0
sebet = []
favorite = []
logs = []
current_user = None

mehsullar = [
    {"id": "1", "ad": "Noutbuk", "qiymet": 1500},
    {"id": "2", "ad": "Smartfon", "qiymet": 800},
    {"id": "3", "ad": "Qulaqlıq", "qiymet": 100},
    {"id": "4", "ad": "Ağıllı Saat", "qiymet": 250}
]

def load_data():
    if not os.path.exists("users.json"):
        with open("users.json", "w", encoding="utf-8") as f:
            json.dump([], f)
    try:
        with open("users.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            # Yalnız strukturu düzgün olan hesabları qaytarır
            if isinstance(data, list):
                return [u for u in data if isinstance(u, dict) and "usrname" in u]
            return []
    except:
        return []

def save_data(data):
    with open("users.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def update_current_user():
    if current_user:
        users = load_data()
        for i, u in enumerate(users):
            if u["usrname"] == current_user["usrname"]:
                users[i] = current_user
                break
        save_data(users)

def log_add(action):
    if current_user:
        logs.append([current_user["usrname"], action, str(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))])

def first_menu():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("[1] Daxil ol\n[2] Yeni hesab\n[0] Çıxış")
    user = input("Siz> ")
    if "1" in user:
        login_page()
    elif "2" in user:
        register_page()
    elif "0" in user:
        print("Çıxmaq istədiyinizə əminsiniz? (Y/n)")
        user_exit = input("Siz> ")
        if "y" in user_exit.lower():
            sys.exit()
        else:
            first_menu()
    else:
        first_menu()

def register_page():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Yeni hesab yaratmaq üçün aşağıdakı məlumatları doldurun:")
    username = input("Adınızı daxil edin> ")
    passwd = input("Şifrənizi daxil edin> ")

    users = load_data()
    for u in users:
        if u["usrname"] == username:
            print("Bu istifadəçi adı artıq mövcuddur.")
            first_menu()
            return

    if username != "" and passwd != "":
        new_user = {
            "usrname": username,
            "password": passwd,
            "balance": 0,
            "lock_until": "null",
            "failed_attempts": 0
        }
        users.append(new_user)
        save_data(users)
        print("Yeni hesab uğurla yaradıldı!")
    else:
        print("Məlumatlar tam daxil edilməyib.")
    first_menu()

def login_page():
    global current_user, login_cehd
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Hesabınıza daxil olmaq üçün aşağıdakı xanaları doldurun!")
    username = input("Adınız> ")
    passwd = input("Şifrəniz> ")

    users = load_data()
    for u in users:
        if u["usrname"] == username and u["password"] == passwd:
            current_user = u
            login_cehd = 0
            log_add("Sistemə daxil oldu.")
            main_menu()
            return

    login_cehd += 1
    print("Ad və ya şifrə yanlışdır.")
    first_menu()

def main_menu():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("[1] Kateqoriyalar\n[2] Səbət\n[3] Sevimlilər \n[4] Tarixçə\n[5] Parametrlər\n[6] Balans\n[0] Çıxış")
    user = input("Siz> ")
    if "1" in user:
        open_shop()
    elif "2" in user:
        open_sebet()
    elif "3" in user:
        open_favorite()
    elif "4" in user:
        show_history()
    elif "5" in user:
        settings()
    elif "6" in user:
        balance_page()
    elif "0" in user:
        global current_user
        print("Çıxmaq istədiyinizə əminsiniz? (Y/n)")
        user_exit = input("Siz> ")
        if "y" in user_exit.lower():
            log_add("Sistemdən çıxdı.")
            current_user = None
            first_menu()
        else:
            main_menu()
    else:
        main_menu()

def open_shop():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Mağaza - Məhsullar:")
    for m in mehsullar:
        print(f"[{m['id']}] {m['ad']} - {m['qiymet']} AZN")
    print("[0] Geri")
    
    secim = input("Məhsul ID-sini seçin və ya geri qayıdın> ")
    if secim == "0":
        main_menu()
    else:
        for m in mehsullar:
            if m["id"] == secim:
                print(f"Seçildi: {m['ad']}")
                print("[1] Səbətə əlavə et\n[2] Sevimlilərə əlavə et\n[0] İmtina")
                alt_secim = input("Siz> ")
                if "1" in alt_secim:
                    sebet.append(m)
                    log_add(f"{m['ad']} səbətə əlavə edildi.")
                    print("Səbətə əlavə olundu!")
                elif "2" in alt_secim:
                    if m not in favorite:
                        favorite.append(m)
                        log_add(f"{m['ad']} sevimlilərə əlavə edildi.")
                        print("Sevimlilərə əlavə olundu!")
                    else:
                        print("Bu məhsul onsuz da sevimlilərdə var.")
        open_shop()

def open_sebet():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Səbətiniz:")
    toplam = 0
    if not sebet:
        print("Səbət boşdur.")
    else:
        for i, m in enumerate(sebet):
            print(f"[{i+1}] {m['ad']} - {m['qiymet']} AZN")
            toplam += m['qiymet']
        print(f"Toplam ödəniləcək məbləğ: {toplam} AZN")
        print("[1] Satın al\n[2] Səbəti təmizlə")
        
    print("[0] Geri")
    secim = input("Siz> ")
    if secim == "1" and sebet:
        if current_user["balance"] >= toplam:
            current_user["balance"] -= toplam
            update_current_user()
            sebet.clear()
            log_add(f"{toplam} AZN dəyərində məhsullar alındı.")
            print("Alış-veriş uğurla tamamlandı!")
        else:
            print("Balansınızda kifayət qədər vəsait yoxdur.")
    elif secim == "2" and sebet:
        sebet.clear()
        print("Səbət təmizləndi.")
    
    if secim != "0":
        open_sebet()
    else:
        main_menu()

def open_favorite():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Sevimlilər:")
    if not favorite:
        print("Siyahı boşdur.")
    else:
        for i, m in enumerate(favorite):
            print(f"[{i+1}] {m['ad']} - {m['qiymet']} AZN")
        print("[1] Təmizlə")
    
    print("[0] Geri")
    secim = input("Siz> ")
    if secim == "1":
        favorite.clear()
        print("Sevimlilər təmizləndi.")
        open_favorite()
    elif secim == "0":
        main_menu()
    else:
        open_favorite()

def show_history():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Əməliyyat Tarixçəsi (Cari Sessiya):")
    if not logs:
        print("Tarixçə boşdur.")
    else:
        for log in logs:
            if log[0] == current_user["usrname"]:
                print(f"[{log[2]}] {log[1]}")
    print("[0] Geri")
    input("Davam etmək üçün Enter basın> ")
    main_menu()

def settings():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Parametrlər:\n[1] Şifrə dəyiş\n[0] Geri")
    secim = input("Siz> ")
    if secim == "1":
        k_sifre = input("Köhnə şifrəni daxil edin> ")
        if k_sifre == current_user["password"]:
            y_sifre = input("Yeni şifrəni daxil edin> ")
            current_user["password"] = y_sifre
            update_current_user()
            log_add("Şifrə dəyişdirildi.")
            print("Şifrə uğurla dəyişdirildi!")
        else:
            print("Köhnə şifrə yanlışdır.")
        settings()
    elif secim == "0":
        main_menu()
    else:
        settings()

def balance_page():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print(f"Cari balansınız: {current_user['balance']} AZN")
    print("[1] Balansı artır\n[0] Geri")
    secim = input("Siz> ")
    if secim == "1":
        try:
            miqdar = float(input("Artırmaq istədiyiniz məbləği daxil edin> "))
            if miqdar > 0:
                current_user["balance"] += miqdar
                update_current_user()
                log_add(f"Balans artırıldı: +{miqdar} AZN")
                print(f"Balans uğurla {miqdar} AZN artırıldı!")
            else:
                print("Düzgün məbləğ daxil edin.")
        except ValueError:
            print("Zəhmət olmasa rəqəm daxil edin.")
        balance_page()
    elif secim == "0":
        main_menu()
    else:
        balance_page()

if __name__ == "__main__":
    first_menu()