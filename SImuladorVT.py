#Projeto que emula um simulador para verificação se compensa para o usuário pedir ou não VT 


#1 - P1

# Variáveis de armazenamento para o Resumão
total_pessoas_simuladas = 0
pessoas_vale_vt = 0
economia_total_vt = 0.0
soma_gasto_mensal = 0.0
maior_gasto_mensal = 0.0

# Lista para guardar os nomes individuais de cada usuário simulado
lista_pessoas = []

print("--- SIMULADOR DE VALE-TRANSPORTE ---")

#2 - P2

# Loop principal para simular quantas pessoas forem necessárias
while True:
    iniciar = input("Deseja realizar a simulação? (s/n): ").lower()
    if iniciar == 'n':
        break
    elif iniciar != 's':
        print("Por favor, digite 's' para simular ou 'n' para encerrar.")
        continue
        
    total_pessoas_simuladas = total_pessoas_simuladas + 1

    # Pergunta o NOME do trabalhador para o nosso resumão
    nome_trabalhador = input("Qual é o seu nome? ")

    # Entradas para solicitar os dados.
    salario_bruto = float(input("Informe o salário bruto (R$): "))
    
    while True: # While apenas para determinar o limite de até 26 dias
        dias_trabalho = int(input("Dias de trabalho no mês (1 a 26): "))
        if 1 <= dias_trabalho <= 26:
            break # Sai do loop porque a resposta foi válida
        else:
            print("Erro! O número de dias deve ser entre 1 e 26.")

#3 - P3

    gasto_diario = 0.0
    
    # TARIFAS ATUALIZADAS (Conforme as regras do sistema)
    onibus = 5.00
    metro_trem = 5.40
    onibus_mt = 8.90

    # Loop apenas para validar a resposta (garantir que seja sim ou não )
    while True:
        pergunta_integracao = input("Você utiliza integração? (s/n): ").lower()
        if pergunta_integracao == "s" or pergunta_integracao == "n":
            break # Sai do loop porque a resposta foi válida
        else:
            print("Resposta inválida! Por favor, digite 's' ou 'n' para verificarmos do jeito certo, bobinho(a)")

#4 - P4

    # Condição para o usuário que utiliza integração.
    if pergunta_integracao == "s":

        while True: # While para determinar o limite de até 8 conduções
            qtd_conducoes = int(input("Quantas conduções você usa por dia? (Ida e Volta de 1 a 8): "))
            if 1 <= qtd_conducoes <= 8:
                break
            else:
                print("Erro!! O limite de conduções diárias é de 1 até 8. Digite Novamente, por favor.")

        qtd_onibus = 0
        qtd_metro = 0

        for i in range(qtd_conducoes):
            print(f"Selecione a {i+1}º Condução:")
            print("1 - Apenas Ônibus (pagando R$ 5,00)") 
            print("2 - Apenas Metrô/Trem (R$ 5,40)")
            
            tipo_tarifa = int(input("Qual condução você utiliza no seu dia a dia? (1 ou 2): "))
            
            if tipo_tarifa == 1:
                qtd_onibus = qtd_onibus + 1
            elif tipo_tarifa == 2:
                qtd_metro = qtd_metro + 1
            else:
                print("Opção inválida.")
                
        # Cálculo inteligente para cruzar 1 ônibus com 1 metrô e cobra a tarifa de integração
        if qtd_metro == 0 and qtd_onibus > 0:
            gasto_diario = onibus * 2  
        else:
            # Se misturou ônibus e metrô, faz os pares para calcular a integração de ambos!!!!!!!!!!
            if qtd_onibus < qtd_metro:
                pares_integracao = qtd_onibus
            else:
                pares_integracao = qtd_metro
                
            onibus_sobrando = qtd_onibus - pares_integracao
            metro_sobrando = qtd_metro - pares_integracao
            
            gasto_diario = (pares_integracao * onibus_mt) + (onibus_sobrando * onibus) + (metro_sobrando * metro_trem)

#5 - P5

    # Condição para o usuário que não usa integração.
    elif pergunta_integracao == "n":
        
        while True: # While para determinar o limite de até 8 conduções
            qtd_conducoes = int(input("Quantas conduções você utiliza por dia? (de 1 a 8): "))
            if 1 <= qtd_conducoes <= 8:
                break
            else:
                print("Erro!! O limite de conduções diárias é de 1 até 8. Digite Novamente, por favor.")
        
        for i in range(qtd_conducoes):      
            print(f"Selecione a {i+1}ª Condução: ")
            print("1 - Ônibus (R$ 5,00)")
            print("2 - Metrô/Trem (R$ 5,40)")
            
            tipo_tarifa = int(input("Qual tipo de condução? (1 ou 2): "))
            
            if tipo_tarifa == 1: 
                gasto_diario = gasto_diario + onibus 
            elif tipo_tarifa == 2: 
                gasto_diario = gasto_diario + metro_trem 
            else:
                print("Opção inválida.")

    print(f"Seu gasto diário total é isso aqui, cumpade: R$ {gasto_diario}")

#6 - P6

    # REGRAS DO DESAFIO (Cálculos de VT)
    
    gasto_mensal = gasto_diario * dias_trabalho
    desconto_vt = salario_bruto * 0.06 # Desconto estipulado em 6% do salário bruto
    
    print(f"Gasto total no mês: R$ {gasto_mensal}")
    print(f"Desconto de 6% (VT): R$ {desconto_vt}")

    # Determinando os dados para o resumão logo a baixo
    soma_gasto_mensal += gasto_mensal
    if gasto_mensal > maior_gasto_mensal:
        maior_gasto_mensal = gasto_mensal

# Variáveis temporárias para salvar os dados individuais dessa pessoa
    status_vt = ""
    economia_pessoa = 0.0

#7 - P7

    # Decisão se vale a pena o VT
    if gasto_mensal > desconto_vt:
        economia_pessoa = gasto_mensal - desconto_vt
        print(f"Resultado: VALE A PENA pedir o VT! Você economiza R$ {economia_pessoa}")
        
        pessoas_vale_vt = pessoas_vale_vt + 1
        economia_total_vt = economia_total_vt + economia_pessoa
        status_vt = "Vale a pena"
        
    elif gasto_mensal == desconto_vt:
        print("Resultado: TANTO FAZ pedir o VT. O gasto mensal é igual ao valor do desconto.")
        status_vt = "Tanto faz"
        
    else:
        print("Resultado: NÃO COMPENSA pedir o VT. O desconto no salário é maior que o gasto em transporte.")
        status_vt = "Não compensa"

    # Alerta de 10% do salário

    if gasto_mensal > (salario_bruto * 0.10) and dias_trabalho >= 20:
        print("ALERTA: O seu gasto mensal com transporte passa de 10% do seu salário!")

    # Salvando os dados do trabaiador atual na nossa lista!

    lista_pessoas.append({
        "nome": nome_trabalhador,
        "gasto_mensal": gasto_mensal,
        "status_vt": status_vt,
        "economia": economia_pessoa})

#8 - P8

# Resumão de tudo (Quando o usuário encerra o programa)

print("RESUMO DAS SIMULAÇÕES")

if total_pessoas_simuladas > 0:
    # 1. Apresentando os resultados por nome
    print("--- RESULTADOS INDIVIDUAIS ---")
    for pessoa in lista_pessoas:
        print(f"Trabalhador(a): {pessoa['nome']}")
        print(f" -> Gasto Mensal: R$ {pessoa['gasto_mensal']}")
        print(f" -> Pedir VT? {pessoa['status_vt']}")
        if pessoa['economia'] > 0:
            print(f" -> Economia: R$ {pessoa['economia']}")

#9 - P9

    # 2. Resumão com os totais e médias

    print(" --- TOTAIS GERAIS ---")

    gasto_medio = soma_gasto_mensal / total_pessoas_simuladas

    print(f"Total de pessoas simuladas: {total_pessoas_simuladas}")
    print(f"Para quantas vale a pena pedir VT: {pessoas_vale_vt}")
    print(f"Economia total de todas as pessoas: R$ {economia_total_vt}")
    print(f"Gasto médio mensal de transporte: R$ {gasto_medio}")
    print(f"Maior gasto mensal registrado: R$ {maior_gasto_mensal}")
    
else:
    print("O simulador foi encerrado sem nenhuma simulação.")