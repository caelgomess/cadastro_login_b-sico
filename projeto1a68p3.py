while True:
    pergunta_usuario = input('Digite o seu usuario: ')
    senha_usuario = input('Digite sua senha: ')
    usuario = 'Cael'
    senha = '1234'

    if pergunta_usuario == usuario and senha_usuario == senha:
        print(f'Bem vindo, {pergunta_usuario}')
        break
    else:
        print('Usuário ou senha inválido. Tente novamente')
    