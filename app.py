menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[c] Cadastrar
[q] Sair

=> """



saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
usuarios = []

def sacar(*, saldo, valor, extrato, limite, numero_saques):
            excedeu_saldo = valor > saldo

            excedeu_limite = valor > limite

            excedeu_saques = numero_saques >= LIMITE_SAQUES

            if excedeu_saldo:
                print("Operacao falhou! Voce nao tem saldo suficiente.")

            elif excedeu_limite:
                print("Operacao falhou! O valor do saque excede o limite.")

            elif excedeu_saques:
                print("Operacao falhou! Numero maximo de saques excedido.")

            elif valor > 0:
                saldo -= valor
                extrato += f"Saque: R$ {valor:.2f}\n"
                numero_saques += 1
            
            else:
                print("Operacao falhou! O valor informado e invalido.")

            return saldo, extrato, numero_saques

def depositar(saldo, extrato, valor, /):
            if valor > 0:
                saldo += valor
                extrato += f"Deposito: R$ {valor:.2f}\n"
                print(f"Deposito de R$ {valor:.2f} realizado com sucesso")

            else:
                print("Operacao falhou! O valor informado e invalido.")

            return saldo, extrato

def exibir_extratos(saldo, /, *, extrato, ):
            print("\n================ EXTRATO ================")
            print("Nao foram realizadas movimentacoes." if not extrato else extrato)
            print(f"\nSaldo: R$ {saldo:.2f}")
            print("==========================================")

def cadastro(usuarios):
    nome = input("Qual seu nome? ")

    cpf = input(f"Ola {nome}, qual seu CPF? ")

    cpf = input(f"Ola {nome}, qual seu CPF? ")

    while not cpf.isdigit():
        print("CPF invalido! Digite somente numeros.")
        cpf = input("Insira um CPF valido: ")

    while True:
            cpf_existente = False
            
            for usuario in usuarios:
                if cpf == usuario[1]:
                    cpf_existente = True
            
            if cpf_existente == True:
                    print("CPF ja cadastratado")
                    cpf = input("Insira um CPF valido: ")
            else:
                    break                                  

    while True:
        resposta_cpf = input(f"CPF: {cpf}, deseja alterar? [s]/[n] ")

        if resposta_cpf == "s":
            cpf = input("Informe seu novo CPF: ")
        elif resposta_cpf == "n":
            break

       
        while True:
            
            cpf_existente = False
            for usuario in usuarios:
                    if cpf == usuario[1]:
                        cpf_existente = True

            if cpf_existente == True:
                print("CPF ja cadastratado")
                cpf = input("Insira um CPF valido: ")
            else:
                break                   
                    
                
    endereco = input(f"{nome}, qual seu endereco? ")

    while True:
        resposta_end = input(f"Endereco: {endereco}, deseja alterar? [s]/[n] ")

        if resposta_end == "s":
            endereco = input("Informe seu novo endereco: ")
        elif resposta_end == "n":
            break

    data_nasc = input(f"{nome}, qual sua data de nascimento? ")

    while True:
        resposta_dat = input(f"Data de nascimento: {data_nasc}, deseja alterar? [s]/[n] ")

        if resposta_dat == "s":
            data_nasc = input("Informe sua nova data de nascimento: ")
        elif resposta_dat == "n":
            break

    
            
    usuario = [nome, cpf, data_nasc, endereco]
    usuarios.append(usuario)

    print("------------------------------------------")
    print("     Cadastro realizado com sucesso!"      )
    print("------------------------------------------")

while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do deposito: "))
        saldo, extrato = depositar(
             saldo, extrato, valor
        )

        

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = sacar(
             saldo=saldo, 
             valor=valor, 
             extrato=extrato, 
             limite=limite, 
             numero_saques=numero_saques
        )
            

    elif opcao == "e":
        exibir_extratos(saldo, extrato=extrato)

    elif opcao == "c":
          cadastro(usuarios)

    elif opcao == "q":
        break

    else:
        print("Operacao invalida, por favor selecione novamente a operacao desejada.")



