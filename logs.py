import logging

logger = logging.getLogger("computerRepair")

logger.setLevel(logging.INFO)

logger.propagate = False
file_handler = logging.FileHandler(
    "logs/app.log",
    encoding="utf-8"
)
file_handler.setLevel(logging.INFO) #設定檔案紀錄的最低等級

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt = "%Y-%m-%d %H:%M:%S"  #format時間排版規則
)

file_handler.setFormatter(formatter) #套用到file_handler

logger.addHandler(file_handler) #把file_handler加入logger

console_handler = logging.StreamHandler()

console_handler.setLevel(logging.WARNING)

console_handler.setFormatter(formatter)

logger.addHandler(console_handler)