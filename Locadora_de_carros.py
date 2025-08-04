#Inicia a tela inicial do menu
import os
import time

carros_disponiveis = {
    'Chevrolet Tracker': 120,
    'Chevrolet Onix': 90,
    'Chevrolet Spin': 150,
    'Hyundai HB20': 85,
    'Hyundai Tucson': 120,
    'Fiat Uno': 60,
    'Fiat Mobi': 70,
    'Fiat Pulse': 130
}
carros_alugados = {}

dias_aluguel= []
        
def mostrar_portifolio(carros_disponiveis, carros_alugados, aluguel_dias):
    
    i=0
    print("Os carros disponiveis são: \n ==========")
    for carro, diaria in carros_disponiveis.items():
        print (f'{carro} | diária  R$ {diaria}/dia')
         
    if not carros_alugados:
        print(" Não temos nenhum carro alugado no momento")
    else:
            for car, val in carros_alugados.items():
                
                print (f'O veículo {car}  está alugado no valor da diária de R$ {val} por {aluguel_dias[i]} dias' )
                i=i+1
            
def alugar_carro(carros_disponiveis,carros_alugados,dias_aluguel):

    mostrar_portifolio(carros_disponiveis, carros_alugados,dias_aluguel)
    i=0
    while True:
        print("Qual carro deseja alugar?")
        escolha= input()
        print("Quantos dias deseja alugar o carro")
        aluguel_dias = int(input())
        for chave in carros_disponiveis:
            if chave == escolha:
                print(f'Você alugou o carro {chave}')
                dias_aluguel.append(aluguel_dias)
                print(f"O valor do aluguel será de R$ {aluguel_dias*carros_disponiveis[escolha]}")
                carros_alugados[chave] =  carros_disponiveis.pop(chave)
                #for chav in  carros_alugados:
                #carros_alugados[chav] = carros_alugados[chav]*aluguel_dias
                break
          
            i = i+1
        
        if i >= 8:
            print(" Não há carros  disponiveis para sua escolha")
            break
        if not carros_disponiveis:
            print("Todos os carros estão alugados")
            break
       
        break
   
    return carros_disponiveis,carros_alugados, dias_aluguel
   
    
def devolver_carro(carros_alugados,carros_disponiveis,dias_aluguel):
    mostrar_portifolio(carros_disponiveis, carros_alugados,dias_aluguel)
    i=0
    while True:
        print("Qual carro deseja devolver?")
        escolha= input()
        for chave2 in carros_alugados:
            if chave2 == escolha:
                print(f'Você devolveu o carro {chave2}')
                carros_disponiveis[chave2] =  carros_alugados.pop(chave2)
                dias_aluguel.pop(i)
                break
            i=i+1
        break
    return carros_alugados,carros_disponiveis,dias_aluguel

while True:
        os.system('cls')
        print("Bem vindo \n==========")
        print('O que deseja fazer? \n==========')
        print('[1] Alugar um carro | [2] Mostrar o portifólio | [3] Devolver o carro \n')
        escolha= float(input())
        if escolha== 1:
            alugar_carro(carros_disponiveis,carros_alugados,dias_aluguel)
        elif escolha== 2:
            mostrar_portifolio(carros_disponiveis, carros_alugados,dias_aluguel)
        elif escolha== 3:
            devolver_carro(carros_alugados,carros_disponiveis,dias_aluguel)
        else:
            print("Opção inválida")
            continue

        print("=========== \n")
        print("Pressiona 0 para continuar | 1 para sair")
        
        opt= float(input())


        if  opt == 1:
            time.sleep(2)
            print("Finalizando o programa!!")
            time.sleep(1)
            break