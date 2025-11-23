menu = """
================ CÁLCULO DE TANQUE ====================
0. Sair
1. Mostrar dados dos tanques
2. O que o programa faz
3. Cálculo para adicionar material sólido no tanque
4. Cálculo para adicionar material líquido no tanque
======================================================="""

print(menu)

"""
tanque_03a16 = {
    "codigo": 'tanque_03a16'
    "altura": 158,
    "fator": 15.42,
    "funil": 176
}

tanque_22e23 = {
    "codigo": 'tanque_22e23'
    "altura": 180,
    "fator": 33,
    "funil": 440
}

tanque_25a32 = {
    "codigo": 'tanque_25a32'
    "altura": 180,
    "fator": 17.67,
    "funil": 448
}

tanque_33a36 = {
    "codigo": 'tanque_33a36'
    "altura": 180,
    "fator": 17.67,
    "funil": 353
}
tanque_39a44 = {
    "codigo": 'tanque_39a44'
    "altura": 185,
    "fator": 17.67,
    "funil": 353
}

tanque_37e38 = {
    "codigo": 'tanque_37e38'
    "altura": 200,
    "fator": 17.67,
    "funil": 175
}

tanque_1_2_47 = {
    "codigo": 'tanque_1_2_47'
    "altura": 141,
    "fator": 32,
    "funil": 761
}

tanque_48e49 = {
    "codigo": 'tanque_48e49'
    "altura": 160,
    "fator": 24.32,
    "funil": 317
}

tanque_45e46 = {
    "codigo": 'tanque_45e46'
    "altura": 195,
    "fator": 49.06,
    "funil": 0
}
"""


# DICIONÁRIO COM TODOS OS TANQUES
TANQUES = {
    "03a16": {"altura": 158, "fator": 15.42, "funil": 176},
    "22e23": {"altura": 180, "fator": 33, "funil": 440},
    "25a32": {"altura": 180, "fator": 17.67, "funil": 448},
    "33a36": {"altura": 180, "fator": 17.67, "funil": 353},
    "39a44": {"altura": 185, "fator": 17.67, "funil": 353},
    "37e38": {"altura": 200, "fator": 17.67, "funil": 175},
    "1_2_47": {"altura": 141, "fator": 32, "funil": 761},
    "48e49": {"altura": 160, "fator": 24.32, "funil": 317},
    "45e46": {"altura": 195, "fator": 49.06, "funil": 0}
}

def calculo_quantidadedematerial_cm(tanque_codigo, espaco_vazio):

    if tanque_codigo not in TANQUES:
        print("O código que você insirou não está cadastrado ou não existe.")

    dados_tanque = TANQUES[tanque_codigo]
    altura = dados_tanque["altura"]

    # QUANTIDADE DE MATERIAL PRESENTE NO TANQUE EM CM
    quantidade_material_cm = altura - espaco_vazio

    print(f"Quantidade de material em cm: {quantidade_material_cm} cm.")

    if quantidade_material_cm < 0:
        return "O espaço vazio é maior que a altura total do tanque."
    
    return quantidade_material_cm

def calculo_materialsolido(tanque_codigo, quantidade_material_cm, fator_material_tanque, percentual_materialsolido):

    dados_tanque = TANQUES[tanque_codigo]
    fator = dados_tanque["fator"]
    funil = dados_tanque["funil"]
    
    # CORREÇÃO DO TANQUE EM KG
    correcao_materialsolido = ((quantidade_material_cm * fator) + funil) * fator_material_tanque * percentual_materialsolido
    return correcao_materialsolido

def calculo_materialliquido(tanque_codigo, quantidade_material_cm, fator_material_tanque, percentual_materialliquido, fator_material_adicionar):
    
    dados_tanque = TANQUES[tanque_codigo]
    fator = dados_tanque["fator"]
    funil = dados_tanque["funil"]

    # CORREÇÃO DO TANQUE EM KG
    kg_material_tanque = ((quantidade_material_cm * fator) + funil) * fator_material_tanque
    
    correcao_materialliquido = (kg_material_tanque * percentual_materialliquido) / fator_material_adicionar
    return correcao_materialliquido

while True:
    try:
        escolha = int(input("Escolha uma opção: "))
        

    except ValueError:
        print("Insira uma opção válida!")
        
    if escolha == 0:
        print("Programa finalizado.")
        break

    elif escolha == 1:
        print(TANQUES)

    elif escolha == 2:
        print("O programa realiza cálculos da quantidade de material sólido ou líquido a ser adicionado nos tanques.")

    elif escolha == 3:
        try:
            tanque_codigo = input("Insira o código do tanque(ex: 33a36): ").strip()
            espaco_vazio = float(input("Insira o espaço vazio do tanque em cm: "))

            resultado_quantidadematerial = calculo_quantidadedematerial_cm(tanque_codigo, espaco_vazio)

            # SE A FUNÇÃO RETORNAR UM ERRO(STR)
            if isinstance(resultado_quantidadematerial, str):
                print(resultado_quantidadematerial)
                continue

            quantidade_material_cm = resultado_quantidadematerial

            fator_material_tanque = float(input('Insira o fator do material que está presente no tanque: '))
            percentual_materialsolido = float(input('Insira o percentual que deseja adicionar ao tanque(ex: 0.1 para 10%): '))

            resultado_correcaomaterialsolido = calculo_materialsolido (tanque_codigo, quantidade_material_cm, fator_material_tanque, percentual_materialsolido)
            print(f"Adicionar: {resultado_correcaomaterialsolido:.2f} kg.")

        except ValueError:
            print("Insira um valor numérico válido para o espaço vazio, fator ou percentual.")
    
    elif escolha == 4:
        try:
            tanque_codigo = input("Insira o código do tanque(ex: 33a36): ").strip()
            espaco_vazio = float(input("Insira o espaço vazio do tanque em cm: "))

            resultado_quantidadematerial = calculo_quantidadedematerial_cm(tanque_codigo, espaco_vazio)

            # SE A FUNÇÃO RETORNAR UM ERRO(STR)
            if isinstance(resultado_quantidadematerial, str):
                print(resultado_quantidadematerial)
                continue

            quantidade_material_cm = resultado_quantidadematerial

            fator_material_tanque = float(input('Insira o fator do material que está presente no tanque: '))
            percentual_materialliquido = float(input('Insira o percentual que deseja adicionar ao tanque(ex: 0.1 para 10%): '))
            fator_material_adicionar = float(input('Insira o fator do material que irá adicionar ao tanque: '))
            
            resultado_correcaomaterialliquido = calculo_materialliquido(tanque_codigo, quantidade_material_cm, fator_material_tanque, percentual_materialliquido, fator_material_adicionar)

            if isinstance(resultado_correcaomaterialliquido, str):
                print(f"Adicionar: {resultado_correcaomaterialliquido:.2f} L.")

            print(f"Adicionar: {resultado_correcaomaterialliquido:.2f} L.")

        except ValueError:
            print("Insira um valor numérico válido para o espaço vazio, fator ou percentual.")


    