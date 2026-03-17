

tarefas = []

while True:
    print("\n" + "="*35)
    print(f"  GERENCIADOR DE TAREFAS [{len(tarefas)}]")
    print("="*35)
    print(" 1. Adicionar Nova Tarefa")
    print(" 2. Listar Todas as Tarefas")
    print(" 3. Remover Tarefa")
    print(" 4. Encerrar Sistema")
    print("-" * 35)

    opção= input("Escolha (1-4): ").strip()

    if opção == "1":
        nova = input("\nNome da tarefa: ").strip()
        if nova:
            tarefas.append(nova)
            print(">> SUCESSO: Registro salvo.")
        else:
            print(">> ERRO: Nome inválido.")

    elif opcao == "2":
        print("\n" + "-"*13 + " LISTAGEM " + "-"*13)
        if not tarefas:
            print("Nenhuma tarefa encontrada.")
        else:
            for i, t in enumerate(tarefas, 1):
                print(f" {i:02d} | {t}")
        print("-" * 36)

    elif opção == "3":
        if not tarefas:
            print("\n>> ERRO: Lista vazia.")
            continue
        try:
            idx = int(input("\nNúmero da tarefa para remover: ")) - 1
            if 0 <= idx < len(tarefas):
                confirma = input(f"Confirmar exclusão de '{tarefas[idx]}'? (s/n): ").lower()
                if confirma == 's':
                    removida = tarefas.pop(idx)
                    print(f">> SUCESSO: '{removida}' removida.")
                else:
                    print(">> CANCELADO: Ação abortada.")
            else:
                print(">> ERRO: Posição inválida.")
        except ValueError:
            print(">> ERRO: Digite apenas números.")

    elif opcao == "4":
        if input("\nSair do sistema? (Sim/Não): ").lower() == 'Sim':
            print("Encerrando... Até logo!")
            break

