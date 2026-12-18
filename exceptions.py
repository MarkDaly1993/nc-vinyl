class AddressNotFoundError(Exception):
    def __init__(self,code=404,message='address could not be located'):
        self.code = code
        self.message = message