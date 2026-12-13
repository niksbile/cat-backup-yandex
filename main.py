import requests
import json
import os

GROUP_NAME = "AIE-студенты"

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