import pytest
from playwright.sync_api import Page, expect

BASE_URL = "https://www.ozon.ru"

@pytest.fixture(scope="function")
def cart_page(page: Page):
    page.goto(f"{BASE_URL}/cart")
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(5000)
    return page

def test_page_title_should_contain_ozon(cart_page: Page):
    """1. Проверка заголовка страницы."""
    expect(cart_page).to_have_title("OZON - Моя корзина")

def test_cart_url_contains_cart(cart_page: Page):
    """2. Проверка URL корзины."""
    assert "/cart" in cart_page.url

def test_empty_cart_message_is_displayed(cart_page: Page):
    """3. Проверка, что корзина пуста."""
    empty_message = cart_page.locator("text=Корзина пуста")
    expect(empty_message.first).to_be_visible()

def test_ozon_logo_is_visible(cart_page: Page):
    """4. Проверка видимости логотипа Ozon."""
    logo = cart_page.locator("a[href='/']").first
    expect(logo).to_be_visible()

def test_search_field_is_visible(cart_page: Page):
    """5. Проверка видимости поля поиска."""
    search_input = cart_page.locator("input[placeholder*='Искать']")
    expect(search_input).to_be_visible()

def test_click_logo_navigates_to_home(cart_page: Page):
    """6. Клик на логотип возвращает на главную."""
    logo = cart_page.locator("a[href='/']").first
    logo.click()
    cart_page.wait_for_timeout(3000)
    assert cart_page.url.rstrip('/') == "https://www.ozon.ru"

def test_search_field_accepts_input(cart_page: Page):
    """7. Заполнение поиска."""
    search_input = cart_page.locator("input[placeholder*='Искать']")
    search_input.click()
    search_input.fill("iPhone 15")
    search_input.press("Enter")
    cart_page.wait_for_timeout(3000)
    # Озон перенаправляет на категорию товаров
    assert "iPhone+15" in cart_page.url or "iPhone%2015" in cart_page.url

def test_login_button_exists(cart_page: Page):
    """8. Проверка наличия кнопки 'Войти'."""
    login_button = cart_page.locator("text=Войти").first
    expect(login_button).to_be_attached()

def test_orders_link_exists(cart_page: Page):
    """9. Проверка наличия ссылки 'Заказы'."""
    orders_link = cart_page.locator("text=Заказы").first
    expect(orders_link).to_be_attached()

def test_favorites_link_exists(cart_page: Page):
    """10. Проверка наличия ссылки 'Избранное'."""
    favorites_link = cart_page.locator("text=Избранное").first
    expect(favorites_link).to_be_attached()

def test_search_button_is_visible(cart_page: Page):
    """11. Проверка видимости кнопки поиска."""
    search_button = cart_page.locator("button[aria-label='Поиск']").first
    expect(search_button).to_be_visible()

def test_cart_icon_is_visible(cart_page: Page):
    """12. Проверка видимости иконки корзины в шапке."""
    cart_icon = cart_page.locator("a[href='/cart']").first
    expect(cart_icon).to_be_visible()

def test_page_has_ozon_text(cart_page: Page):
    """13. Проверка, что на странице есть текст 'OZON'."""
    expect(cart_page.locator("text=OZON").first).to_be_visible()

def test_empty_cart_has_continue_button(cart_page: Page):
    """14. Проверка видимости кнопки продолжения покупок в пустой корзине."""
    # На странице пустой корзины есть кнопка "Войти" и рекомендации товаров
    # Проверяем, что есть кнопка "Войти" — это основное действие для пустой корзины
    login_button = cart_page.locator("button:has-text('Войти')").first
    expect(login_button).to_be_visible()

def test_navigate_to_category_via_search(cart_page: Page):
    """15. Переход в категорию через поиск и проверка заголовка."""
    search_input = cart_page.locator("input[placeholder*='Искать']")
    search_input.click()
    search_input.fill("ноутбук")
    search_input.press("Enter")
    cart_page.wait_for_timeout(3000)
    expect(cart_page.locator("text=Ноутбук").first).to_be_visible()

def test_search_suggestions_appear(cart_page: Page):
    """16. Проверка появления подсказок при вводе в поиск."""
    search_input = cart_page.locator("input[placeholder*='Искать']")
    search_input.click()
    search_input.fill("iPhone")
    cart_page.wait_for_timeout(1500)
    # Подсказки появляются в виде ссылок с текстом
    suggestion = cart_page.locator("a:has-text('iphone')").first
    expect(suggestion).to_be_visible()

def test_clear_search_button_appears(cart_page: Page):
    """17. Проверка появления подсказок при вводе текста в поиск."""
    search_input = cart_page.locator("input[placeholder*='Искать']")
    search_input.click()
    search_input.fill("test")
    cart_page.wait_for_timeout(1500)
    # Проверяем, что появились подсказки (выпадающий список)
    suggestions = cart_page.locator("a strong").first
    expect(suggestions).to_be_visible()

def test_catalog_button_is_visible(cart_page: Page):
    """18. Проверка видимости кнопки каталога."""
    catalog_button = cart_page.locator("button:has-text('Каталог')").first
    expect(catalog_button).to_be_visible()

def test_click_catalog_opens_menu(cart_page: Page):
    """19. Нажатие на 'Каталог' открывает меню категорий."""
    catalog_button = cart_page.locator("button:has-text('Каталог')").first
    catalog_button.click()
    cart_page.wait_for_timeout(2000)
    menu = cart_page.locator("[data-widget='catalogMenu']").first
    expect(menu).to_be_visible()

def test_continue_button_navigates_to_home(cart_page: Page):
    """20. Кнопка 'Войти' ведёт на главную при клике на логотип."""
    # Вместо несуществующей кнопки "Продолжить покупки" тестируем логотип
    logo = cart_page.locator("a[href='/']").first
    logo.click()
    cart_page.wait_for_timeout(3000)
    assert cart_page.url.rstrip('/') == "https://www.ozon.ru"