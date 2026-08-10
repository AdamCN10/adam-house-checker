import logging
import subprocess
import sys
import time
from pathlib import Path

import schedule

PROJECT_DIR = Path(r"C:\Users\adamc\Documents\GitHub\adam-house-checker")
SCRIPT = PROJECT_DIR / "src" / "under700_mailer.py"
LOG_FILE = PROJECT_DIR / "scheduler.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

def ejecutar_script():
    logging.info("Iniciando script: %s", SCRIPT)

    try:
        resultado = subprocess.run(
            [sys.executable, str(SCRIPT)],
            cwd=str(PROJECT_DIR),
            capture_output=True,
            text=True,
            timeout=1800,
        )

        logging.info("Código de salida: %s", resultado.returncode)

        if resultado.stdout:
            logging.info("Salida:\n%s", resultado.stdout)

        if resultado.stderr:
            logging.error("Error:\n%s", resultado.stderr)

    except Exception:
        logging.exception("Error al ejecutar el script")


# Cambia estos horarios si lo necesitas
schedule.every().monday.at("09:00").do(ejecutar_script)
schedule.every().tuesday.at("09:00").do(ejecutar_script)

logging.info("Scheduler iniciado")
logging.info("Script configurado: %s", SCRIPT)

while True:
    schedule.run_pending()
    time.sleep(30)