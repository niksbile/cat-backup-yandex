import requests
import json
import os
import time
from tqdm import tqdm

GROUP_NAME = "AIEPYAPI-164"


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


# Get картинки

def get_cat_url(text):
    encoded = requests.utils.quote(text)
    api_url = f"https://cataas.com/cat/says/{encoded}?json=true"
    
    print("Получаем URL кота")
    resp = requests.get(api_url, timeout=10)
    data = resp.json()
    image_url = data.get("url")
    
    if not image_url:
        print("Не удалось получить URL картинки.")
        return None
    
    print(f"URL получен: {image_url}")
    return image_url


# Upload на диск

def upload_file(token, local_file, remote_name, folder):
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": f"/{folder}/{remote_name}", "url": image_url, "overwrite": "true"}
    
    # ссылка
    resp = requests.get(
        "https://cloud-api.yandex.net/v1/disk/resources/upload",
        headers=headers,
        params=params
    )

    if resp.status_code in (202, 201):
        print(f"Загрузка запущена: {remote_name}")
        return True          # ИСПРАВЛЕНО: явный return True
    else:
        print(f"Ошибка загрузки по URL: {resp.status_code}")
        print(resp.text)
        return False
    


# сохранение json

def save_info(token, remote_path):
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": remote_path, "fields": "size,name"}
    
    resp = requests.get(
        "https://cloud-api.yandex.net/v1/disk/resources",
        headers=headers,
        params=params
    )
    data = resp.json()
    
    result = [{
        "file_name": data.get("name"),
        "size_bytes": data.get("size")
    }]
    
    with open("uploaded_files.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print("JSON сохранён: uploaded_files.json")


# Шапка

def main():
    print("Бэкап кошек на Яндекс.Диск")

    text = input("Введите текст для картинки: ").strip()
    token = input("Введите токен Яндекс.Диска: ").strip()
    
    if not text or not token:
        print("Текст и токен не могут быть пустыми")
        return

# tqdm
    steps = ["Создание папки", "Получение URL кота", "Загрузка на Диск", "Сохранение JSON"]
    pbar = tqdm(total = len(steps), desc = "Выполнение")


    if not create_folder(token, GROUP_NAME):
        pbar.close()
        return
    pbar.update(1)

    image_url = get_cat_url(text)
    if not image_url:
        pbar.close()
        return
    pbar.update(1)

    remote_name = f"{text}.jpg"
    remote_path = f"/{GROUP_NAME}/{remote_name}"
    if not upload_url(token, image_url, remote_name, GROUP_NAME):
        pbar.close()
        return 
    pbar.update(1)

    # время на скачку
    time.sleep(2)
    save_info(token, remote_path)
    pbar.update(1)
    pbar.close()

    print("Done")

if __name__ == "__main__":
    main()