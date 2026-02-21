import sys
class CustomException(Exception):
    def __init__(self,message:str,error_detail:Exception=None):
        super().__init__(message)
        self.error_message=self.get_detailed_error_message(message,error_detail)
        #since we are inheriting from the base Exception class, we need to call the constructor of the base class using super() and pass the error message to it. 
        #This ensures that the error message is properly initialized in the base Exception class.
        super().__init__(self.error_message)
        self.error_detail=error_detail

    @staticmethod
    def get_detailed_error_message(message,error_detail) -> str:
        #storing exception traceback details in a variable
        #other details like exception type and exception value
        #sso they are stored inside of _, _ 
        _,_,exc_tb=sys.exc_info() 
        file_name = exc_tb.tb_frame.f_code.co_filename
        line_number = exc_tb.tb_lineno

        return (
            f"{message} |\n"
            f"Error: {error_detail} |\n"
            f"File Name: {file_name} |\n"
            f"Line Number: {line_number} |\n"
        )
    

    def __str__(self):
        return self.error_message