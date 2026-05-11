import logging
import os
from datetime import datetime
from selenium import webdriver

from tests.test_tp1 import test_authentication, test_dropdown, test_add_remove

os.makedirs("screenshots", exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("tp1_results.log"),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)

driver = None

try:
    print("=" * 60)
    print("  TP1 — Contrôle d'accès et vérifications d'interface")
    print("=" * 60)

    logger.info("Initialisation du WebDriver...")
    driver = webdriver.Chrome()
    driver.maximize_window()
    logger.info("WebDriver initialisé")

    test_authentication(driver, logger)
    test_dropdown(driver, logger)
    test_add_remove(driver, logger)

    print()
    print("=" * 60)
    print("  TOUS LES TESTS SONT PASSES !")
    print("=" * 60)
    logger.info("FIN : tous les tests ont réussi")

except AssertionError as e:
    logger.error(f"Assertion échouée : {e}")
    if driver:
        screenshot = f"screenshots/assertion_fail_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        driver.save_screenshot(screenshot)
        logger.info(f"Screenshot sauvegardé : {screenshot}")

except Exception as e:
    import traceback
    logger.error(f"Erreur inattendue : {e}")
    logger.error(traceback.format_exc())
    if driver:
        screenshot = f"screenshots/error_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        driver.save_screenshot(screenshot)
        logger.info(f"Screenshot sauvegardé : {screenshot}")

finally:
    if driver:
        logger.info("Fermeture du WebDriver...")
        driver.quit()
        logger.info("WebDriver fermé")
