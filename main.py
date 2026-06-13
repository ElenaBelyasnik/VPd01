import requests
import json
from country_info import format_country_info

def get_request():
    url = input("\nВведите URL для GET-запроса: ").strip()
    
    params = {}
    params_input = input("Введите параметры запроса (key1=value, key2=value) или нажмите Enter, чтобы пропустить: ").strip()
    
    if params_input:
        for pair in params_input.split(','):
            if '=' in pair:
                key, value = pair.split('=', 1)
                params[key.strip()] = value.strip()
    
    try:
        response = requests.get(url, params=params)
        print(f"\nСтатус-код: {response.status_code}")
        print(f"Тело ответа:\n{response.text}")
    except requests.exceptions.RequestException as e:
        print(f"\nОшибка запроса: {e}")

def post_request():
    url = input("\nВведите URL для POST-запроса: ").strip()
    
    print("Введите данные для тела запроса (JSON):")
    json_data = input("JSON: ").strip()
    
    data = None
    if json_data:
        try:
            data = json.loads(json_data)
        except json.JSONDecodeError as e:
            print(f"Ошибка парсинга JSON: {e}")
            return
    
    try:
        response = requests.post(url, json=data)
        print(f"\nСтатус-код: {response.status_code}")
        print(f"Тело ответа:\n{response.text}")
    except requests.exceptions.RequestException as e:
        print(f"\nОшибка запроса: {e}")

def main():
    print("\nТестовый модуль для HTTP-запросов")
    
    while True:
        print("\n--- Меню ---")
        print("1. Выполнить GET-запрос")
        print("2. Выполнить POST-запрос")
        print("3. Сделать GET-запрос по стране (красивый вывод)")
        print("4. Выход")
        
        choice = input("\nВыберите действие (1-4): ").strip()
        
        if choice == '1':
            get_request()
        elif choice == '2':
            post_request()
        elif choice == '3':
            country = input("Введите страну: ").strip()
            if country:
                format_country_info(country)
            else:
                print("Страна не указана.")
        elif choice == '4':
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()
