while True: 
    a = int(input('Entre com valor de a: '))
    b = int(input('Entre com valor de b: '))

    print('a == b',a == b)
    print('a != b',a != b)
    print('a >= b',a >= b)
    print('a > b',a > b)
    print('a <= b',a <= b)
    print('a < b',a < b)

    condicao = (a >= b) or (a != b)
    if condicao:
        print('executou o if da condição')
    else:
        print('executou o else da condição')



