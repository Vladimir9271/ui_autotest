from data import user

def test_sample_form(bank_home_page):
    """5.1 проверяет регистрацию пользователя"""
    page = bank_home_page.open_sample_form()

    page.fill_valid_data(
        user.FIRST_NAME,
        user.LAST_NAME,
        user.EMAIL,
        user.PASSWORD,
    )

    longest = max(page.hobbies(), key=len)

    page.select_hobby("Sports")
    page.select_gender("male")

    page.enter_about(
        f"Самое длинное слово :{longest}"
    )

    page.register()

    assert page.success_message() == "User registered successfully!"