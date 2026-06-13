import requests
import json
from colorama import init, Fore, Style
from http_client import get, post, print_response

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
        response = get(url, params=params)
        print_response(response)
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
        response = post(url, json_data=data)
        print_response(response)
    except requests.exceptions.RequestException as e:
        print(f"\n{Fore.RED}Ошибка запроса: {e}{Style.RESET_ALL}")

def make_get_country_request(country: str) -> None:
    url = "https://countriesnow.space/api/v0.1/countries/population/q"
    params = {"country": country}
    
    print_colored("\n╔═══════════════════════════════════════════════════════╗", Fore.GREEN)
    print_colored(f"║  Информация о населении страны: {country}             ║", Fore.GREEN, Style.BRIGHT)
    print_colored("╚═══════════════════════════════════════════════════════╝\n", Fore.GREEN)
    
    try:
        response = get(url, params=params, timeout=15)
        data = response.json()
        
        if data.get("error") is False and "data" in data:
            country_data = data["data"]
            
            print_colored(f"  Страна: {country_data.get('country', 'Неизвестно')}", Fore.CYAN, Style.BRIGHT)
            print_colored(f"  Код: {country_data.get('code', 'Неизвестно')}", Fore.CYAN)
            print_colored(f"  ISO3: {country_data.get('iso3', 'Неизвестно')}\n", Fore.CYAN)
            
            print_colored(f"  {'─'*50}", Fore.YELLOW)
            print_colored(f"  История населения:", Fore.YELLOW, Style.BRIGHT)
            print_colored(f"  {'─'*50}\n", Fore.YELLOW)
            
            population_counts = country_data.get("populationCounts", [])
            
            if population_counts:
                print_colored(f"  {'Год':<10} {'Население':>20}", Fore.MAGENTA, Style.BRIGHT)
                print_colored(f"  {'─'*32}", Fore.MAGENTA)
                
                for entry in population_counts:
                    year = entry.get("year", "N/A")
                    value = entry.get("value", 0)
                    formatted_value = f"{value:,.0f}".replace(",", " ")
                    print_colored(f"  {year:<10} {formatted_value:>20}", Fore.WHITE)
                
                print_colored(f"\n  {'─'*32}", Fore.MAGENTA)
                print_colored(f"  Всего записей: {len(population_counts)}", Fore.MAGENTA)
                
                if len(population_counts) >= 2:
                    first = population_counts[0].get("value", 0)
                    last = population_counts[-1].get("value", 0)
                    first_year = population_counts[0].get("year", "")
                    last_year = population_counts[-1].get("year", "")
                    change = last - first
                    percent = ((last - first) / first * 100) if first > 0 else 0
                    
                    print_colored(f"\n  Изменение с {first_year} по {last_year} год:", Fore.CYAN, Style.BRIGHT)
                    print_colored(f"    Начальное: {first:,.0f}".replace(",", " "), Fore.WHITE)
                    print_colored(f"    Конечное:  {last:,.0f}".replace(",", " "), Fore.WHITE)
                    if change >= 0:
                        print_colored(f"    Изменение: +{change:,.0f} ({percent:+.2f}%)".replace(",", " "), Fore.GREEN)
                    else:
                        print_colored(f"    Изменение: {change:,.0f} ({percent:+.2f}%)".replace(",", " "), Fore.RED)
            else:
                print_colored(f"  Нет данных о населении", Fore.RED)
            
            print_colored(f"\n{'='*60}\n", Fore.GREEN)
        
        else:
            print_colored(f"\n  Ошибка: {data.get('msg', 'Неизвестная ошибка')}", Fore.RED)
    
    except requests.exceptions.Timeout:
        print_colored(f"\n  Ошибка: запрос превысил время ожидания (15 секунд)", Fore.RED)
        print_colored(f"{'='*60}\n", Fore.GREEN)
    except requests.exceptions.RequestException as e:
        print_colored(f"\n  Ошибка запроса: {e}", Fore.RED)
        print_colored(f"{'='*60}\n", Fore.GREEN)
    except json.JSONDecodeError as e:
        print_colored(f"\n  Ошибка парсинга JSON: {e}", Fore.RED)
        print_colored(f"{'='*60}\n", Fore.GREEN)

def get_random_dog():
    """Запрашивает случайное изображение собаки"""
    url = "https://dog.ceo/api/breeds/image/random"
    
    print_colored("\n╔═══════════════════════════════════════════════════════╗", Fore.MAGENTA)
    print_colored("║  Получение случайного изображения собаки              ║", Fore.MAGENTA, Style.BRIGHT)
    print_colored("╚═══════════════════════════════════════════════════════╝\n", Fore.MAGENTA)
    
    try:
        response = get(url, timeout=15)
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
        print("1. GET-запрос по URL")
        print("2. Информация о стране")
        print("3. Случайная собака")
        print("0. Выход")
        
        choice = input("\nВыберите действие (0-3): ").strip()
        
        if choice == '1':
            get_request()
        elif choice == '2':
            country = input("Введите страну: ").strip()
            if country:
                make_get_country_request(country)
            else:
                print("Страна не указана.")
        elif choice == '3':
            get_random_dog()
        elif choice == '0':
            print_colored("\n  До свидания!\n", Fore.CYAN, Style.BRIGHT)
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()
