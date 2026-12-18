from data import user

def test_login_fields(login_page):
    """4.1 проверяет поля авторизации"""
    assert login_page.is_username_displayed()
    assert login_page.is_password_displayed()
    assert not login_page.is_login_enabled()
    
def test_successful_login(login_page):
    """4.2 проверяет успешную авторизацию"""
    login_page.login(
        user.VALID_USERNAME,
        user.VALID_PASSWORD,
        user.USERNAME_DESCRIPTION,
    )

    assert login_page.success_message() == "You're logged in!!"
    
def test_invalid_login(login_page):
    """4.3 проверяет неуспешную авторизацию"""
    login_page.login(
        user.INVALID_USERNAME,
        user.INVALID_PASSWORD,
        user.INVALID_USERNAME,
    )

    assert login_page.error_message() == ("Username or password is incorrect")
    
def test_logout(login_page):
    """4.4 проверяет выход из аккаунта"""
    login_page.login(
        user.VALID_USERNAME,
        user.VALID_PASSWORD,
        user.USERNAME_DESCRIPTION,
    )

    assert login_page.success_message() == "You're logged in!!"

    login_page.logout()

    assert login_page.is_username_displayed()
    assert login_page.is_password_displayed()