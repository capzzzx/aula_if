x1 = input('Entre com o x1 ')
y1 = input('Entre com o y1 ')
w1 = input('Entre com o w1 ')
h1 = input('Entre com o h1 ')

x2 = input('Entre com o x2 ')
y2 = input('Entre com o y2 ')
w2 = input('Entre com o w2 ')
h2 = input('Entre com o h2 ')

nao_esta_cruzando_em_y = (y2 + h2 < y1) or (y2 > y1+h1)
esta_cruzando_em_y = (y2+h2 >= y1 and y2+h2 <= y1+h1) or ( y2 >= y1 and y2 <= y1+h1)

nao_esta_cruzando_em_x = (x2 + w2 < x1) or (x2 > x1+w1)
esta_cruzand_em_x      = ( x2+w2 >= x1 and x2+w2 <= x1+w1) or (x2 >= x1 and x2 <= x1 +w1)

if esta_cruzando_em_y and esta_cruzand_em_x:
    print('Os poligonos estão cruzando')
else:
    print('Os poligonos não estão cruzando')

