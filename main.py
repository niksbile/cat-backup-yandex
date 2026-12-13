import requests
import json
import os

GROUP_NAME = "AIE-студенты"


# Создание папки

def create_folder(token, folder_name):
    url = "https://cloud-api.yandex.net/v1/disk/resources"
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": f"/{folder_name}"}
    
    resp = requests.put(url, headers=headers, params=params)
    
    if resp.status_code == 201:
        print(f"Папка '{folder_name}' создана.")
        return True
    elif resp.status_code == 409:
        print(f"Папка '{folder_name}' уже есть.")
        return True
    else:
        print(f"Ошибка создания папки: {resp.status_code}")
        return False



def main():
    print("Бэкап кошек на Яндекс.Диск")
    text = input("Введите текст для картинки: ").strip()
    token = input("Введите токен Яндекс.Диска: ").strip()
    
    if not text or not token:
        print("Текст и токен не могут быть пустыми")
        return

    print(f"Текст: '{text}', Группа: '{GROUP_NAME}'")

if __name__ == "__main__":
    main()