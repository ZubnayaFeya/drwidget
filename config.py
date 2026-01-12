from dotenv import load_dotenv
import os
import logging
import logging.config



# Загрузка переменных из .env файла
load_dotenv()

# Конфигурация бота
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Инициализация логгера
logging.config.fileConfig(fname='logging.conf', disable_existing_loggers=False)
logger = logging.getLogger('drwidget')
