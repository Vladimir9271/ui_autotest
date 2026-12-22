from data import user
#3
from config import MEMBERSHIP_URL

def test_home_page_elements(home_page):
    """1.1 проверяет элементы страницы"""

    assert home_page.is_header_displayed(), (
        "шапка страницы не отображается"
    )
    assert home_page.is_navigation_displayed(), (
        "навигационное меню не отображается"
    )
    assert home_page.is_join_now_displayed(), (
        "кнопка Join Now не отображается"
    )
    assert home_page.is_courses_displayed(), (
        "блок курсов не отображается"
    )
    assert home_page.is_footer_displayed(), (
        "футер не отображается"
    )

def test_header_menu(home_page):
    """1.2 проверяет верхнее меню"""
    actual = set(home_page.header_menu())
    missing = user.HEADER_LINKS - actual

    assert not missing, (
        f"отсутствуют элементы верхнего меню: {missing}"
    )

def test_popular_courses(home_page):
    """1.3 проверяет карточки курсов"""
    titles = home_page.course_titles()
    links = home_page.course_links()

    assert len(titles) == 3, (
        f"неверное количество названий курсов, "
        f"ожидалось: 3, получено: {len(titles)}"
    )
    assert len(links) == 3, (
        f"неверное количество ссылок на курсы, "
        f"ожидалось: 3, получено: {len(links)}"
    )

def test_footer(home_page):
    """1.4 проверяет футер"""

    actual_titles = set(home_page.footer_titles())
    actual_links = set(home_page.footer_links())

    assert user.FOOTER_TITLES <= actual_titles, (
        f"отсутствуют заголовки футера: "
        f"{user.FOOTER_TITLES - actual_titles}"
    )
    assert user.FOOTER_LINKS <= actual_links, (
        f"отсутствуют ссылки футера: "
        f"{user.FOOTER_LINKS - actual_links}"
    )

def test_sticky_navigation(home_page):
    """2 проверяет меню при прокрутке"""
    assert home_page.is_navigation_in_viewport(), (
        "навигационное меню не отображается до прокрутки"
    )

    home_page.scroll_to_footer()

    position = home_page.scroll_position()
    assert position > 0, (
        f"не удалось прокрутить страницу вниз, позиция: {position}"
    )
    assert home_page.is_navigation_in_viewport(), (
        "навигационное меню не отображается после прокрутки вниз"
    )

    home_page.scroll_to_top()

    position = home_page.scroll_position()
    assert position == 0, (
        f"не удалось прокрутить страницу вверх, "
        f"ожидалось: 0, получено: {position}"
    )
    assert home_page.is_navigation_in_viewport(), (
        "навигационное меню не отображается после прокрутки вверх"
    )

def test_membership_navigation(home_page):
    """3: проверяет переход на страницу Membership."""
    membership_page = home_page.open_membership()

    heading = membership_page.heading()
    assert heading == "The Lifetime Membership Club", (
        f"неверный заголовок страницы, "
        f"ожидалось: The Lifetime Membership Club, получено: {heading}"
    )
    actual_url = membership_page.current_url()
    assert actual_url == MEMBERSHIP_URL, (
        f"неверный URL страницы, "
        f"ожидалось: {MEMBERSHIP_URL}, получено: {actual_url}"
    )