from faker import Faker

fake = Faker()

VALID_USERNAME = "angular"
VALID_PASSWORD = "password"
USERNAME_DESCRIPTION = "angular"

INVALID_USERNAME = fake.user_name()
INVALID_PASSWORD = fake.password()

FIRST_NAME = fake.first_name()
LAST_NAME = fake.last_name()
EMAIL = fake.email()
PASSWORD = fake.password()

POST_CODE = fake.postcode
CURRENCY = "Dollar"

FOOTER_TITLES = {
    "Courses",
    "Company",
    "Support",
}

FOOTER_LINKS = {
    "Selenium",
    "Playwright",
    "Appium",
    "API Testing",
    "AI Testing",
    "About Us",
    "Lifetime Membership",
    "Upcoming Batches",
    "Contact",
    "Help Center",
    "Privacy Policy",
    "Terms of Service",
    "Refund Policy",
}

HEADER_LINKS = {
    "Home",
    "Courses",
    "Batches",
    "Lifetime Membership",
    "Practice App",
    "About",
    "Contact",
    "Member Login",
    "Join Now",
}