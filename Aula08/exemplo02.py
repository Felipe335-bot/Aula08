alunos = []

for n in range(2):
    print(f'\n-----Aluno {n + 1}-----')
    nome = input('informe seu nome: ')
    
    notas = []
    for i in range(2):
        nota = float(input(f'informe a nota{i + 1}: '))
        notas.append(nota)

    media = sum(notas) / len(notas)
    print(media)

    aluno = {
    'Nome': nome,
    'Notas': notas,
    'Media': media,
    }

    alunos.append(aluno)

#exibindo os dados
for estudante in alunos:    
   print(f'Nome: {estudante ["Nome"]} e a média é: {estudante ["Media"]}')

