from data import user
#3
from config import MEMBERSHIP_URL

def test_home_page_elements(home_page):
    """1.1 проверяет элементы страницы"""

    assert home_page.is_header_displayed()
    assert home_page.is_navigation_displayed()
    assert home_page.is_join_now_displayed()
    assert home_page.is_courses_displayed()
    assert home_page.is_footer_displayed()
     
def test_header_menu(home_page):
    """1.2 проверяет верхнее меню"""

    actual = home_page.header_menu()

    actual = set(home_page.header_menu())
    missing = user.HEADER_LINKS - actual
    
    assert not missing
    
def test_popular_courses(home_page):
    """1.3 проверяет карточки курсов"""
    titles = home_page.course_titles()
    links = home_page.course_links()

    assert len(titles) == 3
    assert len(links) == 3
    
def test_footer(home_page):
    """1.4 проверяет футер"""

    actual_titles = set(home_page.footer_titles())
    actual_links = set(home_page.footer_links())

    assert user.FOOTER_TITLES <= actual_titles
    assert user.FOOTER_LINKS <= actual_links
    
def test_sticky_navigation(home_page):
    """2 проверяет меню при прокрутке"""
    assert home_page.is_navigation_in_viewport()

    home_page.scroll_to_footer()

    assert home_page.scroll_position() > 0
    assert home_page.is_navigation_in_viewport()

    home_page.scroll_to_top()

    assert home_page.scroll_position() == 0
    assert home_page.is_navigation_in_viewport()
    
def test_membership_navigation(home_page):
    """3: проверяет переход на страницу Membership."""
    membership_page = home_page.open_membership()

    assert membership_page.heading() == "The Lifetime Membership Club"
    assert membership_page.current_url() == MEMBERSHIP_URL