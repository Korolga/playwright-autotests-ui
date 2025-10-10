from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()  # Создание контекста
    page = context.new_page()  # Создание страницы

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    # login_email_input = page.get_by_test_id('login-form-email-input').locator('input')
    # expect(login_email_input).to_be_visible()
    # login_email_input.fill("user.name@gmail.com")

    # login_password_input = page.get_by_test_id('login-form-password-input').locator('input')
    # expect(login_password_input).to_be_visible()
    # login_password_input.fill("password")

    # login_button = page.get_by_test_id('login-page-login-button')
    # expect(login_button).to_be_visible()
    #
    # registration_link = page.get_by_test_id("login-page-registration-link")
    # registration_link.click()

    # registration_email_input = page.get_by_test_id('registration-form-email-input').locator('input')
    # expect(registration_email_input).to_be_visible()
    # registration_email_input.fill("user.name@gmail.com")
    #
    # registration_username_input = page.get_by_test_id('registration-form-password-input').locator('input')
    # expect(registration_username_input).to_be_visible()
    # registration_username_input.fill("username")
    #
    # registration_password_input = page.get_by_test_id('registration-form-password-input').locator('input')
    # expect(registration_password_input).to_be_visible()
    # registration_password_input.fill("password")
    #
    # registration_button = page.get_by_test_id('registration-page-registration-button')
    # expect(registration_button).to_be_visible()
    # registration_button.click()
    #
    # dashboard_title = page.get_by_test_id('dashboard-toolbar-title-text')
    # expect(dashboard_title).to_be_visible()

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    email_input = page.get_by_test_id('registration-form-email-input').locator('input')
    email_input.fill('user.name@gmail.com')

    username_input = page.get_by_test_id('registration-form-username-input').locator('input')
    username_input.fill('username')

    password_input = page.get_by_test_id('registration-form-password-input').locator('input')
    password_input.fill('password')

    registration_button = page.get_by_test_id('registration-page-registration-button')
    registration_button.click()

    # Сохраняем состояние браузера (куки и localStorage) в файл для дальнейшего использования
    context.storage_state(path="browser-state.json")

    context = browser.new_context(storage_state="browser-state.json") # Указываем файл с сохраненным состоянием
    page = context.new_page()

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses")

    page.wait_for_timeout(5000)

    courses_title = page.get_by_test_id('courses-list-toolbar-title-text')
    expect(courses_title).to_be_visible()
    expect(courses_title).to_have_text("Courses")

    empty_context_paragraph = page.get_by_test_id('courses-list-empty-view-title-text')
    expect(empty_context_paragraph).to_be_visible()
    expect(empty_context_paragraph).to_have_text("There is no results")

    icon_empty_paragraph = page.get_by_test_id('courses-list-empty-view-icon')
    expect(icon_empty_paragraph).to_be_visible()

    empty_context_paragraph = page.get_by_test_id('courses-list-empty-view-description-text')
    expect(empty_context_paragraph).to_be_visible()
    expect(empty_context_paragraph).to_have_text("Results from the load test pipeline will be displayed here")