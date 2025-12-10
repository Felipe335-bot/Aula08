vendedores = []

for n in range(3):
    print(f'\n-----vendedor {n + 1}-----')
    nome = input(f'informe o nome do vendedor{n +1}: ')

    vendas = []
    for i in range(5):
        venda = float(input(f'informe a venda{i + 1}: '))
        vendas.append(venda)
    
    total = sum(vendas)

    media = sum(vendas) / len(vendas)

    vendedor = {
    'Nome': nome,
    'Vendas': vendas,
    'Total': total,
    'Media': media,
    }

    vendedores.append(vendedor)

for i in vendedores:    
   print(f'Nome: {i ["Nome"]} - Vendas: {i ["Vendas"]} - Total é: {i ["Total"]} - média é: {i ["Media"]} ')