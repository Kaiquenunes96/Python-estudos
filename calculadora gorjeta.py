while True:
    print("\n--- NOVO ATENDIMENTO ---")
    entrada = input("Digite o valor da conta (ou 'sair' para encerrar): ").lower()

    if entrada == "sair":
        print("Encerrando o sistema... Até logo!")
        break # Isso para o programa na hora!

    valor_conta = float(entrada)
    qualidade_servico = input("Defina a qualidade do serviço entre (Bom, Regular ou Ruim)") .lower()

    if qualidade_servico == "bom":
      gorjeta = valor_conta * 0.20
      total = valor_conta + gorjeta
      print(f"R$ {gorjeta:.2f} - Esse é o valor da gorjeta (20%)")
      print(f"esse é o valor da conta:{total:.2f}")
    elif qualidade_servico == "regular":
       gorjeta = valor_conta * 0.10
       total = valor_conta + gorjeta 
       print(f"R$ {gorjeta:.2f} - Esse é o valor da gorjeta (10%)")
       print(f"esse é o valor da conta: {total:.2f}")
    else: 
      print("Não haverá gorjeta")
      print(f"Esse é o valor total da conta: {valor_conta:.2f}")