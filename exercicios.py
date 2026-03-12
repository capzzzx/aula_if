
genero = input('qual é o seu genero? M/H: ')
idade = int(input('qual é a sua idade?: '))
valor_de_compra = float(input('digite o valor da compra: '))
Vip = input('você é VIP? ')
            
desconto = 0


if idade > 70: 
    desconto = desconto + 15


if idade >= 50 and idade <= 70:
    desconto = desconto + 10


if  Vip == 'S':
    desconto = desconto + 5

if valor_de_compra >= 500:
    desconto = desconto + 5

print('O percentual de desconto é de ', desconto)
valor_liquido = valor_de_compra - valor_de_compra*desconto/100
print('O valor de pagamento é de: ', valor_liquido)
