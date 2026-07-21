import logging

logger = logging.getLogger(__name__)

#  add handler to the logger
fileHandler = logging.FileHandler('logfile1.log')
streamHandler = logging.StreamHandler()

# level and format for the handlers
fileHandler.setLevel(logging.ERROR)
streamHandler.setLevel(logging.WARNING)

# format for the handlers
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
fileHandler.setFormatter(formatter)
streamHandler.setFormatter(formatter)

logger.addHandler(fileHandler)
logger.addHandler(streamHandler)

logger.warning('this is a warning message')
logger.error('this is an error message')
logger.info('this is an info message')
