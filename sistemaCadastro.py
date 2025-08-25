print('Bem-Vindo a Empresa de Samuel Correa Justino')  
print('-' * 50)


lista_funcionarios = []
id_global = 5218689


def cadastrar_funcionario(id):  # Feito para cadastrar um funcionário
    print('-----MENU CADASTRAR FUNCIONÁRIO-----')
    ru = input('Qual o RU do funcionário? ')
    nome = input('Por favor, entre com o nome do Funcionário: ')
    setor = input('Por favor, entre com o setor do Funcionário: ')
    salario = float(input('Por favor, entre com o salário do Funcionário: '))


    funcionario = {
        'id': id,
        'ru': ru,
        'nome': nome,
        'setor': setor,
        'salario': salario
    }
    lista_funcionarios.append(funcionario.copy())  # .append e .copy para adicionar a lista_funcionarios as info


def consultar_funcionarios():  # Feito para consultar um funcionário
    while True:
        print('\n--- CONSULTAR FUNCIONÁRIOS ---')
        print('1. Consultar Todos')
        print('2. Consultar por ID')
        print('3. Consultar por Setor')
        print('4. Retornar ao menu')


        opcao = input('>>')


        if opcao == '1':
            if len(lista_funcionarios) == 0:
                print('Nenhum funcionário cadastrado.')
            else:
                for func in lista_funcionarios:  # func = funcionário
                    print('ID:', func['id'])
                    print('Nome:', func['nome'])
                    print('Setor:', func['setor'])
                    print('Salário:', func['salario'])
                    print('------------------------')


        elif opcao == '2':
            try:
                id_busca = int(input('Informe o ID do funcionário: '))
                achou = False
                for func in lista_funcionarios:
                    if func['id'] == id_busca:
                        print('ID:', func['id'])
                        print('Nome:', func['nome'])
                        print('Setor:', func['setor'])
                        print('Salário:', func['salario'])
                        print('------------------------')
                        achou = True
                        break
                if not achou:
                    print('Funcionário com esse ID não encontrado.')
            except ValueError:
                print('Digite apenas números para o ID.') # Caso nao digite números no ID


        elif opcao == '3':
            setor_busca = input('Informe o setor: ').strip().lower()
            achou = False
            for func in lista_funcionarios:
                if func['setor'].strip().lower() == setor_busca:
                    print('ID:', func['id'])
                    print('Nome:', func['nome'])
                    print('Setor:', func['setor'])
                    print('Salário:', func['salario'])
                    print('------------------------')
                    achou = True
            if not achou:
                print('Nenhum funcionário encontrado nesse setor.')


        elif opcao == '4':
            print('Voltando ao menu principal...')
            break


        else:
            print('Opção inválida. Tente novamente.')


def remover_funcionario():
    if len(lista_funcionarios) == 0:
        print('Nenhum funcionário cadastrado para remover.')
        return


    deletar = input('Qual ID do funcionário que deseja remover? ')


    for func in lista_funcionarios: # usando o for para nao ficar em um laço infinito
        if str(func['id']) == deletar:
            lista_funcionarios.remove(func)
            print('Funcionário removido com sucesso.')
            return  # aqui volta para o menu


    print('Id inválido')


while True: # Aqui e um laço que puxa todas as def de cima para funcionar
    print('----- MENU PRINCIPAL -----')
    print('Escolha a opção desejada:')
    print('1 - Cadastrar Funcionário')
    print('2 - Consultar Funcionário')
    print('3 - Remover Funcionário')
    print('4 - Sair')


    opcao = input('>>')


    if opcao == '1':
        cadastrar_funcionario(id_global)
        id_global += 1
    elif opcao == '2':
        consultar_funcionarios()
    elif opcao == '3':
        remover_funcionario()
    elif opcao == '4':
        print('Encerrando o programa...')
        break
    else:
        print('Opção inválida. Tente novamente.')
