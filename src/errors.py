class CalcError(Exception):
    '''Понятные ошибки калькулятора.'''
    
    def __init__(self, message="Неизвестная ошибка!"):
        self.message = message
        super().__init__(self.message)