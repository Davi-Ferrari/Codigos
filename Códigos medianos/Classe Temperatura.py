class Temperatura(object):
    def __init__(self,celcius):
        self.celcius=celcius
    
    def converter_farenheit(self):
        return f'Fahrenheit: {float(self.celcius*9/5+32)}'
    
    def converter_kelvin(self):
        return f'Kelvin: {round(float(self.celcius+273.15),1)}'

b=int(input())    
c=Temperatura(b)
if b < -273:
    print('A temperatura não pode ser menor que o zero absoluto.')
else:
    a=c.converter_kelvin()
    b=c.converter_farenheit()
    print(f'{b}\n{a}')