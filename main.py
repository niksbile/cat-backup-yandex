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


# Get картинки

def download_cat(text):
    encoded = requests.utils.quote(text)
    api_url = f"https://cataas.com/cat/says/{encoded}?json=true"
    
    print("Запрашиваем кота...")
    resp = requests.get(api_url, timeout=10)
    data = resp.json()
    image_url = data.get("url")
    
    if not image_url:
        print("Не удалось получить URL картинки.")
        return None
    
    print(f"Скачиваем: {image_url}")
    img = requests.get(image_url, timeout=20)
    
    filename = f"{text}.jpg"
    with open(filename, "wb") as f:
        f.write(img.content)
    
    print(f"Сохранено локально: {filename}")
    return filename


# Upload на диск

def upload_file(token, local_file, remote_name, folder):
    headers = {"Authorization": f"OAuth {token}"}
    params = {"path": f"/{folder}/{remote_name}", "overwrite": "true"}
    
    # ссылка
    resp = requests.get(
        "https://cloud-api.yandex.net/v1/disk/resources/upload",
        headers=headers,
        params=params
    )
    upload_url = resp.json().get("href")
    
    # Загрузка
    with open(local_file, "rb") as f:
        requests.put(upload_url, files={"file": f})
    
    print(f"Загружено на Диск: {remote_name}")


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


    if not create_folder(token, GROUP_NAME):
        return

    local_file = download_cat(text)
    if not local_file:
        return

    remote_name = f"{text}.jpg"
    remote_path = f"/{GROUP_NAME}/{remote_name}"
    if not upload_file(token, local_file,remote_name, GROUP_NAME):
        return 

    save_info(token, remote_path)

    print("Done")

if __name__ == "__main__":
    main()