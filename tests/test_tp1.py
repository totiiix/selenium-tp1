from pages import LoginPage, SecureAreaPage, DropdownPage, AddRemovePage

USERNAME = "tomsmith"
PASSWORD = "SuperSecretPassword!"


def _check(condition, message, logger):
    assert condition, message
    logger.info(f"  OK : {message}")


def test_authentication(driver, logger):
    logger.info("=" * 50)
    logger.info("PARTIE 1 — Authentification")
    logger.info("=" * 50)

    login_page  = LoginPage(driver)
    secure_page = SecureAreaPage(driver)

    logger.info("Ouverture de la page de login...")
    login_page.open()

    heading = login_page.get_heading()
    _check("Login Page" in heading, f"Titre de la page login : '{heading}'", logger)

    logger.info(f"Saisie des identifiants ({USERNAME})...")
    login_page.login(USERNAME, PASSWORD)

    _check(secure_page.is_on_secure_page(), "Redirection vers la zone sécurisée", logger)

    flash = secure_page.get_flash_message()
    _check("You logged into a secure area!" in flash, "Message de connexion réussie présent", logger)

    _check(secure_page.is_logout_button_present(), "Bouton Logout présent", logger)

    logger.info("Clic sur Logout...")
    secure_page.logout()

    _check(login_page.is_on_login_page(), "Retour sur la page de login après déconnexion", logger)

    flash_after = login_page.get_flash_message()
    _check("You logged out of the secure area!" in flash_after, "Message de déconnexion présent", logger)

    logger.info("Partie 1 : PASSEE")


def test_dropdown(driver, logger):
    logger.info("=" * 50)
    logger.info("PARTIE 2 — Liste déroulante")
    logger.info("=" * 50)

    page = DropdownPage(driver)

    logger.info("Ouverture de la page Dropdown...")
    page.open()

    _check(page.is_dropdown_present(), "Liste déroulante présente", logger)

    logger.info("Sélection de Option 1...")
    page.select_option("Option 1")
    selected = page.get_selected_option()
    _check(selected == "Option 1", f"Option 1 bien sélectionnée : '{selected}'", logger)

    logger.info("Sélection de Option 2...")
    page.select_option("Option 2")
    selected = page.get_selected_option()
    _check(selected == "Option 2", f"Option 2 bien sélectionnée : '{selected}'", logger)

    logger.info("Partie 2 : PASSEE")


def test_add_remove(driver, logger):
    logger.info("=" * 50)
    logger.info("PARTIE 3 — Ajout et suppression d'éléments")
    logger.info("=" * 50)

    page = AddRemovePage(driver)

    logger.info("Ouverture de la page Add/Remove Elements...")
    page.open()

    logger.info("Ajout de 3 éléments...")
    page.add_elements(3)
    count = page.count_delete_buttons()
    _check(count == 3, f"3 boutons Delete présents (trouvé : {count})", logger)

    logger.info("Suppression du premier élément...")
    page.delete_first_element()
    count = page.count_delete_buttons()
    _check(count == 2, f"2 boutons Delete restants (trouvé : {count})", logger)

    logger.info("Suppression de tous les éléments restants...")
    page.delete_all_elements()
    count = page.count_delete_buttons()
    _check(count == 0, f"0 boutons Delete restants (trouvé : {count})", logger)

    logger.info("Partie 3 : PASSEE")
