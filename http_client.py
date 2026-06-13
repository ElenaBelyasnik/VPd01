import requests
from colorama import Fore, Style

def get(url: str, params: dict = None, timeout: int = 10) -> requests.Response:
    """
    Выполняет GET-запрос к указанному URL.
    
    Args:
        url: URL для запроса
        params: Параметры запроса (опционально)
        timeout: Таймаут запроса в секундах (по умолчанию 10)
    
    Returns:
        requests.Response: Объект ответа
    
    Raises:
        requests.exceptions.RequestException: При ошибке запроса
    """
    response = requests.get(url, params=params, timeout=timeout)
    response.raise_for_status()
    return response


def post(url: str, json_data: dict = None, timeout: int = 10) -> requests.Response:
    """
    Выполняет POST-запрос к указанному URL.
    
    Args:
        url: URL для запроса
        json_data: Данные для тела запроса в формате JSON (опционально)
        timeout: Таймаут запроса в секундах (по умолчанию 10)
    
    Returns:
        requests.Response: Объект ответа
    
    Raises:
        requests.exceptions.RequestException: При ошибке запроса
    """
    response = requests.post(url, json=json_data, timeout=timeout)
    response.raise_for_status()
    return response


def print_response(response: requests.Response, message: str = "") -> None:
    """
    Выводит статус-код и тело ответа в цветном формате.
    
    Args:
        response: Объект ответа requests
        message: Дополнительное сообщение (опционально)
    """
    if message:
        print(f"\n{message}")
    print(f"\n{Fore.GREEN}Статус-код: {response.status_code}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Тело ответа:\n{response.text}{Style.RESET_ALL}")
