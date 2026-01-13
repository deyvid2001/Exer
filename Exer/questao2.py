produto = "Camiseta"
valor = 50.00
desconto = 0.20

valor_do_desconto = valor * desconto
valor_com_desconto = valor - valor_do_desconto

print(f'O produto {produto} custa R$ {valor:.2f}')
print(f'O desconto é de R$ {valor_do_desconto:.2f} e o valor com desconto é R$ {valor_com_desconto:.2f}')