# Lista para armazenar os dados dos clientes.
# Cada cliente será um dicionário dentro desta lista.
clientes = []

def adicionar_cliente():
    """
    Função para coletar e adicionar um novo cliente à lista.
    """
    print("\n--- Cadastro de Novo Cliente ---")
    
    # Coleta de dados
    nome_completo = input("Nome Completo: ")
    endereco = input("Endereço (Rua, Número, Cidade): ")
    celular = input("Celular (Ex: 99999-9999): ")
    data_aniversario = input("Data de Aniversário (DD/MM/AAAA): ")
    
    # Cria o dicionário do novo cliente
    novo_cliente = {
        "nome_completo": nome_completo,
        "endereco": endereco,
        "celular": celular,
        "data_aniversario": data_aniversario,
        "compras": []  # Lista vazia para registrar futuras compras
    }
    
    # Adiciona o cliente à lista principal
    clientes.append(novo_cliente)
    print(f"\n✅ Cliente '{nome_completo}' cadastrado com sucesso!")

def visualizar_clientes():
    """
    Função para listar todos os clientes cadastrados.
    """
    if not clientes:
        print("\n😔 Não há clientes cadastrados.")
        return

    print("\n--- Lista de Clientes Cadastrados ---")
    for i, cliente in enumerate(clientes):
        print(f"\nID: {i}")
        print(f"  Nome: {cliente['nome_completo']}")
        print(f"  Endereço: {cliente['endereco']}")
        print(f"  Celular: {cliente['celular']}")
        print(f"  Aniversário: {cliente['data_aniversario']}")
        print(f"  Compras Registradas: {len(cliente['compras'])}")

def adicionar_compra_simples():
    """
    Função simples para registrar uma compra para um cliente existente.
    """
    if not clientes:
        print("\n😔 Não há clientes cadastrados para registrar compras.")
        return

    visualizar_clientes()
    try:
        # Pede o ID do cliente, que é o índice na lista
        id_cliente = int(input("\nDigite o ID do cliente para registrar a compra: "))
        
        if 0 <= id_cliente < len(clientes):
            valor = float(input("Digite o valor da compra (R$): "))
            data_compra = input("Digite a data da compra (DD/MM/AAAA): ")
            
            # Cria um registro de compra e adiciona à lista 'compras' do cliente
            clientes[id_cliente]['compras'].append({
                "valor": valor,
                "data": data_compra
            })
            print(f"\n🛒 Compra de R${valor:.2f} registrada para o cliente '{clientes[id_cliente]['nome_completo']}'.")
        else:
            print("\n❌ ID de cliente inválido.")
    except ValueError:
        print("\n❌ Entrada inválida. Por favor, digite um número inteiro para o ID e um valor numérico para a compra.")


def menu_principal():
    """
    Função que exibe o menu e controla a execução do sistema.
    """
    while True:
        print("\n\n=== Sistema Básico de Cadastro e Compras ===")
        print("1. Cadastrar Novo Cliente")
        print("2. Visualizar Todos os Clientes")
        print("3. Adicionar Compra a Cliente")
        print("4. Sair")
        
        escolha = input("Escolha uma opção (1-4): ")
        
        if escolha == '1':
            adicionar_cliente()
        elif escolha == '2':
            visualizar_clientes()
        elif escolha == '3':
            adicionar_compra_simples()
        elif escolha == '4':
            print("👋 Obrigado por usar o sistema. Até mais!")
            break
        else:
            print("\n❌ Opção inválida. Tente novamente.")

# Execução do sistema
if __name__ == "__main__":
    menu_principal()