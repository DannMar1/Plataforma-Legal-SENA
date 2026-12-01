import os, sys
sys.path.insert(0, '.')
from logic.recuperacion import enviar_codigo_recuperacion

if __name__ == '__main__':
    result = enviar_codigo_recuperacion('pruebadelegalis@gmail.com', '123456')
    print('Resultado envío:', result)
