import requests
import json
from colorama import init, Fore, Style

init(autoreset=True)

def print_colored(text, color, style=""):
    """Выводит текст с цветом и стилем"""
    print(f"{color}{style}{text}{Style.RESET_ALL}")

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
        print(f"\n{Fore.GREEN}Статус-код: {response.status_code}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Тело ответа:\n{response.text}{Style.RESET_ALL}")
    except requests.exceptions.RequestException as e:
        print(f"\n{Fore.RED}Ошибка запроса: {e}{Style.RESET_ALL}")

def post_request():
    url = input("\nВведите URL для POST-запроса: ").strip()
    
    print("Введите данные для тела запроса (JSON):")
    json_data = input("JSON: ").strip()
    
    data = None
    if json_data:
        try:
            data = json.loads(json_data)
        except json.JSONDecodeError as e:
            print(f"{Fore.RED}Ошибка парсинга JSON: {e}{Style.RESET_ALL}")
            return
    
    try:
        response = requests.post(url, json=data)
        print(f"\n{Fore.GREEN}Статус-код: {response.status_code}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Тело ответа:\n{response.text}{Style.RESET_ALL}")
    except requests.exceptions.RequestException as e:
        print(f"\n{Fore.RED}Ошибка запроса: {e}{Style.RESET_ALL}")

def make_get_country_request(country: str) -> None:
    url = "https://countriesnow.space/api/v0.1/countries/population/q"
    params = {"country": country}
    
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        print(f"\n{Fore.GREEN}Статус-код: {response.status_code}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Тело ответа:\n{json.dumps(response.json(), indent=2, ensure_ascii=False)}{Style.RESET_ALL}")
    except requests.exceptions.Timeout:
        print(f"\n{Fore.RED}Ошибка: запрос превысил время ожидания (15 секунд){Style.RESET_ALL}")
    except requests.exceptions.RequestException as e:
        print(f"\n{Fore.RED}Ошибка запроса: {e}{Style.RESET_ALL}")
    except json.JSONDecodeError as e:
        print(f"\n{Fore.RED}Ошибка парсинга JSON: {e}{Style.RESET_ALL}")

def get_random_dog():
    """Запрашивает случайное изображение собаки"""
    url = "https://dog.ceo/api/breeds/image/random"
    
    print_colored("\n╔═══════════════════════════════════════════════════════╗", Fore.MAGENTA)
    print_colored("║  Получение случайного изображения собаки              ║", Fore.MAGENTA, Style.BRIGHT)
    print_colored("╚═══════════════════════════════════════════════════════╝\n", Fore.MAGENTA)
    
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        if data.get("status") == "success":
            image_url = data.get("message", "")
            print_colored(f"  {Fore.GREEN}✓ Успешно!{Style.RESET_ALL}\n", Fore.GREEN, Style.BRIGHT)
            print_colored(f"  {Fore.CYAN}Ссылка на изображение:{Style.RESET_ALL}", Fore.CYAN, Style.BRIGHT)
            print_colored(f"  {Fore.WHITE}{image_url}{Style.RESET_ALL}", Fore.WHITE)
        else:
            print_colored(f"\n  {Fore.RED}Ошибка API: {data.get('message', 'Неизвестная ошибка')}{Style.RESET_ALL}", Fore.RED)
    
    except requests.exceptions.Timeout:
        print_colored(f"\n  {Fore.RED}Ошибка: запрос превысил время ожидания (15 секунд){Style.RESET_ALL}", Fore.RED)
    except requests.exceptions.RequestException as e:
        print_colored(f"\n  {Fore.RED}Ошибка запроса: {e}{Style.RESET_ALL}", Fore.RED)
    except json.JSONDecodeError as e:
        print_colored(f"\n  {Fore.RED}Ошибка парсинга JSON: {e}{Style.RESET_ALL}", Fore.RED)
    
    print_colored(f"\n{'='*60}\n", Fore.MAGENTA)

def main():
    print_colored("\n╔═══════════════════════════════════════════════════════╗", Fore.CYAN)
    print_colored("║  Тестовый модуль для HTTP-запросов                    ║", Fore.CYAN, Style.BRIGHT)
    print_colored("╚═══════════════════════════════════════════════════════╝\n", Fore.CYAN)
    
    while True:
        print_colored("\n--- Меню ---", Fore.YELLOW, Style.BRIGHT)
        print("1. Выполнить GET-запрос")
        print("2. Выполнить POST-запрос")
        print("3. Сделать GET-запрос по стране (красивый вывод)")
        print("4. Случайная собака")
        print("5. Выход")
        
        choice = input("\nВыберите действие (1-5): ").strip()
        
        if choice == '1':
            get_request()
        elif choice == '2':
            post_request()
        elif choice == '3':
            country = input("Введите страну: ").strip()
            if country:
                make_get_country_request(country)
            else:
                print("Страна не указана.")
        elif choice == '4':
            get_random_dog()
        elif choice == '5':
            print_colored("\n  До свидания!\n", Fore.CYAN, Style.BRIGHT)
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()
