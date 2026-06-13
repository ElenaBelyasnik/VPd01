import requests
import json
from colorama import init, Fore, Style

init(autoreset=True)

def print_colored(text, color, style=""):
    """Выводит текст с цветом и стилем"""
    print(f"{color}{style}{text}{Style.RESET_ALL}")

def format_country_info(country: str) -> None:
    """Запрашивает информацию о стране и выводит в красивом формате"""
    url = "https://countriesnow.space/api/v0.1/countries/population/q"
    params = {"country": country}
    
    print_colored(f"\n{'='*60}", Fore.CYAN)
    print_colored(f"  Информация о населении страны: {country}", Fore.CYAN, Style.BRIGHT)
    print_colored(f"{'='*60}\n", Fore.CYAN)
    
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        if data.get("error") is False and "data" in data:
            country_data = data["data"]
            
            print_colored(f"  Страна: {country_data.get('country', 'Неизвестно')}", Fore.GREEN, Style.BRIGHT)
            print_colored(f"  Код: {country_data.get('code', 'Неизвестно')}", Fore.GREEN)
            print_colored(f"  ISO3: {country_data.get('iso3', 'Неизвестно')}\n", Fore.GREEN)
            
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
        
        else:
            print_colored(f"\n  Ошибка: {data.get('msg', 'Неизвестная ошибка')}", Fore.RED)
    
    except requests.exceptions.Timeout:
        print_colored(f"\n  Ошибка: запрос превысил время ожидания (15 секунд)", Fore.RED)
    except requests.exceptions.RequestException as e:
        print_colored(f"\n  Ошибка запроса: {e}", Fore.RED)
    except json.JSONDecodeError as e:
        print_colored(f"\n  Ошибка парсинга JSON: {e}", Fore.RED)
    
    print_colored(f"\n{'='*60}\n", Fore.CYAN)

def main():
    """Основная функция"""
    print_colored("\n╔═══════════════════════════════════════════════════════╗", Fore.CYAN)
    print_colored("║  Программа для получения информации о населении стран ║", Fore.CYAN, Style.BRIGHT)
    print_colored("╚═══════════════════════════════════════════════════════╝\n", Fore.CYAN)
    
    while True:
        country = input("Введите название страны (или 'выход' для завершения): ").strip()
        
        if country.lower() in ["выход", "exit", "quit"]:
            print_colored("\n  До свидания!\n", Fore.CYAN, Style.BRIGHT)
            break
        
        if not country:
            print_colored("  Страна не указана. Попробуйте снова.\n", Fore.YELLOW)
            continue
        
        format_country_info(country)
        print()

if __name__ == "__main__":
    main()
