import logging
import re

class SensitiveDataFilter(logging.Filter):
    def filter(self, record):
        message = record.getMessage()

        message = re.sub(r'(password=)\S+', r'\1***', message, flags=re.IGNORECASE)
        message = re.sub(r'(token=)\S+', r'\1***', message, flags=re.IGNORECASE)
        message = re.sub(r'(secret=)\S+', r'\1***', message, flags=re.IGNORECASE)

        record.msg = message
        record.args = ()

        return True