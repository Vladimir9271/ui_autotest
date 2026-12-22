from data import user

def test_login_fields(login_page):
    """4.1 проверяет поля авторизации"""
    assert login_page.is_username_displayed(), (
        "поле ввода имени пользователя не отображается"
    )
    assert login_page.is_password_displayed(), (
        "поле ввода пароля не отображается"
    )
    assert not login_page.is_login_enabled(), (
        "кнопка входа активна при незаполненных полях"
    )

def test_successful_login(login_page):
    """4.2 проверяет успешную авторизацию"""
    login_page.login(
        user.VALID_USERNAME,
        user.VALID_PASSWORD,
        user.USERNAME_DESCRIPTION,
    )

    message = login_page.success_message()
    assert message == "You're logged in!!", (
        f"не удалось авторизоваться, сообщение: {message}"
    )

def test_invalid_login(login_page):
    """4.3 проверяет неуспешную авторизацию"""
    login_page.login(
        user.INVALID_USERNAME,
        user.INVALID_PASSWORD,
        user.INVALID_USERNAME,
    )

    message = login_page.error_message()
    assert message == "Username or password is incorrect", (
        f"неверное сообщение об ошибке, "
        f"ожидалось: Username or password is incorrect, получено: {message}"
    )

def test_logout(login_page):
    """4.4 проверяет выход из аккаунта"""
    login_page.login(
        user.VALID_USERNAME,
        user.VALID_PASSWORD,
        user.USERNAME_DESCRIPTION,
    )

    message = login_page.success_message()
    assert message == "You're logged in!!", (
        f"не удалось авторизоваться, сообщение: {message}"
    )

    login_page.logout()

    assert login_page.is_username_displayed(), (
        "поле ввода имени пользователя не отображается после выхода"
    )
    assert login_page.is_password_displayed(), (
        "поле ввода пароля не отображается после выхода"
    )