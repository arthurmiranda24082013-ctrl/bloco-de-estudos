print('_______________________________________________________________________________________________________________')
print('                                        BEM VINDO AO BLOCO DE ESTUDO!')
print('_______________________________________________________________________________________________________________')

acertos = 0
escolha2 = int(input('de que serie voce quer o bloco de estudo (1-setimo ano, 2-oitavo ano, 3-nono ano): '))
escolha = int(input('escolha o modo de estudo (1-facil, 2-dificil): '))


if escolha == 1:
    print('OK, no modo facil serao apenas perguntas e respostas sem limite de tentativas e de multipla escolha.')


    if escolha2 == 1:
        print('Você está no bloco do 7º ANO!')

        print('qual a capital do brasil ?:')
        opcoes = int(input('1-parana,2-salvador,3-bahia,4-brasilia:'))
        if opcoes == 4:
            print('✅resposta certa a capitao do brasil é brasilia')
            acertos += 1
        else:
            print('❌resposta errada')

        print('qual o maior planeta do nosso sistema solar')
        opcoes2 = int(input('1-terra,2-marte,3-jupiter,4-saturno:'))
        if opcoes2 == 3:
            print('✅resposta certa o maior planeta do sistema solar é jupiter ')
            acertos += 1
        else:
            print('❌resposta errada')

        print('quanto é 7 vezes 8')
        opcoes3 = int(input('1-56,2-42,3-49,4-64:'))
        if opcoes3 == 1:
            print('✅resposta certa a resposta era 56')
            acertos += 1
        else:
            print('❌resposta errada')

        print(f'voce teve {acertos} acertos')


    elif escolha2 == 2:
        print('Você está no bloco do 8º ANO!')

        print('Qual sistema do corpo humano é responsável por bombear o sangue?')
        opcoes = int(
            input('1-Sistema Digestório, 2-Sistema Cardiovascular, 3-Sistema Respiratório, 4-Sistema Nervoso: '))
        if opcoes == 2:
            print('✅ resposta certa!')
            acertos += 1
        else:
            print('❌ resposta errada!')

        print('Qual é o idioma oficial da Argentina?')
        opcoes = int(input('1-Inglês, 2-Português, 3-Espanhol, 4-Francês: '))
        if opcoes == 3:
            print('✅ resposta certa!')
            acertos += 1
        else:
            print('❌ resposta errada!')

        print('Na equação matemática x + 15 = 40, qual é o valor de x?')
        opcoes = int(input('1-25, 2-15, 3-30, 4-55: '))
        if opcoes == 1:
            print('✅ resposta certa!')
            acertos += 1
        else:
            print('❌ resposta errada!')

        print(f'voce teve {acertos} acertos')


    elif escolha2 == 3:
        print('Você está no bloco do 9º ANO!')

        print('Qual evento histórico deu início à Segunda Guerra Mundial em 1939?')
        opcoes = int(
            input('1-Invasão da Polônia, 2-Queda do Muro de Berlim, 3-Descobrimento do Brasil, 4-Guerra Fria: '))
        if opcoes == 1:
            print('✅ resposta certa!')
            acertos += 1
        else:
            print('❌ resposta errada!')

        print('Qual célula do sangue defende o corpo contra vírus e bactérias?')
        opcoes = int(input('1-Plaquetas, 2-Hemácias, 3-Glóbulos brancos, 4-Plasma: '))
        if opcoes == 3:
            print('✅ resposta certa!')
            acertos += 1
        else:
            print('❌ resposta errada!')

        print('Na química, qual o nome do elemento da tabela periódica representado pela letra O?')
        opcoes = int(input('1-Ouro, 2-Oxigênio, 3-Prata, 4-Hélio: '))
        if opcoes == 2:
            print('✅ resposta certa!')
            acertos += 1
        else:
            print('❌ resposta errada!')

        print(f'voce teve {acertos} acertos')


elif escolha == 2:
    print(
        'OK, no modo hard terao mais perguntas e as perguntas serao mais dificeis alem de voce so passar se acertar 4 de 6 perguntas')


    if escolha2 == 1:
        while True:
            acertos = 0
            print('\n--- INICIANDO A PROVA DO 7º ANO ---')

            print('qual o maior pais do mundo?')
            opcao = int(input('1-vaticano,2-russia,3-china,4-brasil:'))
            if opcao == 2:
                print('✅resposta certa')
                acertos += 1
            else:
                print('❌resposta errada')

            print('qual a maior reagiao do brasil?')
            opcao = int(input('1-sul,2-nordeste,3-norte,4-centro-oeste:'))
            if opcao == 3:
                print('✅resposta certa')
                acertos += 1
            else:
                print('❌resposta errada')

            print('qual o maior animal do planeta?')
            opcao = int(input('1-baleia azul,2-baleia jubarte,3-elefante,4-sucuri:'))
            if opcao == 1:
                print('✅resposta certa')
                acertos += 1
            else:
                print('❌resposta errada')

            print('quanto é 11 vezes 62?')
            opcao = int(input('1-662,2-452,3-756,4-682:'))
            if opcao == 4:
                print('✅resposta certa')
                acertos += 1
            else:
                print('❌resposta errada')

            print('qual o coletivo de lobos?')
            opcao = int(input('1-manada,2-rebanho,3-alcateia,4-cardume:'))
            if opcao == 3:
                print('✅resposta certa')
                acertos += 1
            else:
                print('❌resposta errada')

            print('qual estado brasileiro é mais desenvolvido?')
            opcao = int(input('1-norte,2-sul,3-centro-oeste,4-sudeste:'))
            if opcao == 4:
                print('✅resposta certa')
                acertos += 1
            else:
                print('❌resposta errada')

            print(f'voce teve {acertos} acertos')

            if acertos < 4:
                print('voce nao passou de ano e tera que refazer a prova')
            elif acertos == 4:
                print('voce passou mas por pouco')
                break
            elif acertos > 4:
                print('parabens voce passou ')
                break


    elif escolha2 == 2:
        while True:
            acertos = 0
            print('\n--- INICIANDO A PROVA DO 8º ANO ---')

            print('Qual o maior oceano do planeta Terra?')
            opcao = int(input('1-Atlântico, 2-Pacífico, 3-Índico, 4-Ártico: '))
            if opcao == 2:
                print('✅ correto!')
                acertos += 1
            else:
                print('❌ errado!')

            print('Qual bioma brasileiro é conhecido como a savana brasileira?')
            opcao = int(input('1-Pantanal, 2-Caatinga, 3-Cerrado, 4-Pampa: '))
            if opcao == 3:
                print('✅ correto!')
                acertos += 1
            else:
                print('❌ errado!')

            print('Qual o maior órgão do corpo humano?')
            opcao = int(input('1-Pele, 2-Fígado, 3-Intestino, 4-Coração: '))
            if opcao == 1:
                print('✅ correto!')
                acertos += 1
            else:
                print('❌ errado!')

            print('quanto é 15 vezes 15?')
            opcao = int(input('1-215, 2-150, 3-300, 4-225: '))
            if opcao == 4:
                print('✅ resposta certa!')
                acertos += 1
            else:
                print('❌ resposta errada!')

            print('Qual é o substantivo coletivo usado para um grupo de peixes?')
            opcao = int(input('1-Enxame, 2-Rebanho, 3-Cardume, 4-Alcateia: '))
            if opcao == 3:
                print('✅ resposta certa!')
                acertos += 1
            else:
                print('❌ resposta errada!')

            print('Qual é o país das Américas que possui a economia mais rica do mundo?')
            opcao = int(input('1-Canadá, 2-Brasil, 3-Estados Unidos, 4-México: '))
            if opcao == 3:
                print('✅ resposta certa!')
                acertos += 1
            else:
                print('❌ resposta errada!')

            print(f'voce teve {acertos} acertos')

            if acertos < 4:
                print('voce nao passou de ano e tera que refazer a prova')
            elif acertos == 4:
                print('voce passou mas por pouco')
                break
            elif acertos > 4:
                print('parabens voce passou ')
                break


    elif escolha2 == 3:
        while True:
            acertos = 0
            print('\n--- INICIANDO A PROVA DO 9º ANO ---')

            print('Qual país possui a maior extensão territorial da Europa Ocidental?')
            opcao = int(input('1-Alemanha, 2-França, 3-Espanha, 4-Itália: '))
            if opcao == 2:
                print('✅ correto!')
                acertos += 1
            else:
                print('❌ errado!')

            print('Qual país da Ásia concentra a maior região de floresta temperada?')
            opcao = int(input('1-Índia, 2-Japão, 3-China, 4-Indonésia: '))
            if opcao == 3:
                print('✅ correto!')
                acertos += 1
            else:
                print('❌ errado!')

            print('Qual é o maior animal voador vivo no planeta atualmente?')
            opcao = int(input('1-Condor, 2-Albatroz-viajante, 3-Águia, 4-Pelicano: '))
            if opcao == 2:
                print('✅ correto!')
                acertos += 1
            else:
                print('❌ errado!')

            print('quanto é 25 vezes 25?')
            opcao = int(input('1-525, 2-650, 3-625, 4-725: '))
            if opcao == 3:
                print('✅ resposta certa!')
                acertos += 1
            else:
                print('❌ resposta errada!')

            print('Qual é o substantivo coletivo usado para um grupo de mapas?')
            opcao = int(input('1-Constelação, 2-Almanaque, 3-Atlas, 4-Arquipélago: '))
            if opcao == 3:
                print('✅ resposta certa!')
                acertos += 1
            else:
                print('❌ resposta errada!')

            print('Qual continente usa o Euro como moeda integrada?')
            opcao = int(input('1-América, 2-Ásia, 3-Europa, 4-África: '))
            if opcao == 3:
                print('✅ resposta certa!')
                acertos += 1
            else:
                print('❌ resposta errada!')

            print(f'voce teve {acertos} acertos')

            if acertos < 4:
                print('voce nao passou de ano e tera que refazer a prova')
            elif acertos == 4:
                print('voce passou mas por pouco')
                break
            elif acertos > 4:
                print('parabens voce passou ')
                break