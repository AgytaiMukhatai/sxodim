"""
Jina Reader client for fetching and cleaning web content.
"""

import re
import requests
from urllib.parse import quote

from .config import JINA_ENDPOINT, REQUEST_TIMEOUT, MAX_CONTENT_LENGTH


def fetch_with_jina(url: str, timeout: int = REQUEST_TIMEOUT) -> str:
    """Fetch URL content through Jina Reader.

    Args:
        url: The URL to fetch
        timeout: Request timeout in seconds

    Returns:
        Raw content from Jina Reader or error message
    """
    endpoint = f"{JINA_ENDPOINT}/{quote(url, safe=':/')}"
    try:
        resp = requests.get(endpoint, timeout=timeout)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        return f"Error fetching URL: {e}"


def clean_content(content: str) -> str:
    """Clean scraped content by removing UI noise.

    Args:
        content: Raw content from Jina Reader

    Returns:
        Cleaned content with UI elements removed
    """
    # Remove country code lists (phone selectors)
    content = re.sub(
        r'- United States\+1.*?Åland Islands\+358',
        '',
        content,
        flags=re.DOTALL
    )

    # Remove form elements and UI text
    noise_patterns = [
        r'Войти.*?Регистрация',
        r'Введите номер телефона.*?Отправить',
        r'Введите почту.*?Отправить',
        r'Восстановление пароля.*?Переотправить код',
        r'Выберите город.*?Жетысай',
        r'По номеру телефонаПо почте',
        r'Напишите нам.*?ответим на почту или здесь\.',
        r'Рассылка.*?Подписаться',
        r'О «Давай Сходим».*?© Давай Сходим, \d{4}',
        r'Перед покупкой ознакомьтесь.*?Ознакомлен',
        r'Способ оплаты.*?Публичным договором',
        r'ПРАВИЛА.*?Таныстым',
        r'РусскийРус',
        r'\[Қазақша\].*?\[English\]',
        r'Комментарии \(\d+\)',
    ]

    for pattern in noise_patterns:
        content = re.sub(pattern, '', content, flags=re.DOTALL | re.IGNORECASE)

    # Clean up multiple newlines and spaces
    content = re.sub(r'\n{3,}', '\n\n', content)
    content = re.sub(r' {2,}', ' ', content)

    return content.strip()


def truncate_content(content: str, max_length: int = MAX_CONTENT_LENGTH) -> str:
    """Truncate content if too long.

    Args:
        content: Content to truncate
        max_length: Maximum allowed length

    Returns:
        Truncated content with indicator if truncated
    """
    if len(content) > max_length:
        return content[:max_length] + "\n\n[Content truncated...]"
    return content


def fetch_and_clean(url: str) -> str:
    """Fetch URL via Jina and clean the content.

    Args:
        url: The URL to fetch

    Returns:
        Cleaned and truncated content
    """
    content = fetch_with_jina(url)
    cleaned = clean_content(content)
    return truncate_content(cleaned)
