from pages.main_page import MainPage

link = "http://selenium1py.pythonanywhere.com/"


def test_guest_can_go_to_login_page(browser):
    page = MainPage(browser, link)   # инициализируем Page Object, передаём драйвер и url
    page.open()                      # открываем страницу
    page.go_to_login_page()          # переходим на страницу логина