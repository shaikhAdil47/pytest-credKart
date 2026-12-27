import logging


class log_generator_class:
    @staticmethod
    def loggen_method():
        log_file = logging.FileHandler(".\\Logs\\CredKart_automation_testting.log")
        log_format = logging.Formatter('%(asctime)s - %(levelname)s - %(funcName)s - %(levelno)s - %(message)s')
        log_file.setFormatter(log_format)
        logger = logging.getLogger()
        logger.addHandler(log_file)
        logger.setLevel(logging.INFO)
        return logger

    '''
    info
    warning
    error
    critical
    '''