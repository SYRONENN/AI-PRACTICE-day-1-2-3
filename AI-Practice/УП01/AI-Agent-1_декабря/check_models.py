import os
from pathlib import Path
from dotenv import load_dotenv
from gigachat import GigaChat

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")
try:
    with GigaChat(
        credentials=os.getenv("GIGACHAT_CREDENTIALS"),
        scope=os.getenv("GIGACHAT_SCOPE"),
        ca_bundle_file=str(ROOT / "certs" / "Russian_Trusted_Root_CA.cer")
    ) as client:
        print(client.get_models())
except Exception as error:
    print("Ошибка:", type(error).__name__)