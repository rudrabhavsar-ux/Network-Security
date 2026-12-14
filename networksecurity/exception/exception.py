import sys
from networksecurity.logging import logger

class NetworkSecurityException(Exception):
    def __init__(self,error_message,error_details:sys):
        self.error_message=error_message
        _,_,exc_tb=error_details.exc_info()
        self.lineno=exc_tb.tb_lineno
        self.filename=exc_tb.tb_frame.f_code.co_filename
    def __str__(self):
        return "Error Occured in python Script Name [{0}] at line [{1}] with an error [{2}]".format(
            self.filename,
            self.lineno,
            str(self.error_message)
        )