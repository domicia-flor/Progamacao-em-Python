tarefas = []

def mostrar_menu():
    print("/n--- Menu ---")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Remover tarefas")
    print("4. Sair")

    def adicionar_tarefa():
        tarefa - input("Digite a nova tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada com sucesso!")

        def listar_tarefas():
            if len(tarefas == 0:)
            print("Nenhuma tarefa cadastrada.")
            esla:
            print("/n--- Tarefas ---")
            for i, tarefa in enumerate(tarefas, 1):
                print(f"{i}. {tarefa}")

                def remover_tarefa():
                    listar_tarefas()
                    try:
                        num -int(input("Digite o número da tarefa a remover: "))
                        if i <- num <- len(tarefas):
                            removida - tarefas.pop(num - 1)
                            print(f"Tarefa '{removida}' removida.")
                            else:
                                print("Número inválido")
                                except valueError:
                                    print("Digite um número válido.")

                                    while True:
                                        mostrar_menu()
                                        opcao = input("Escolha uma opção: ")

                                        if opcao == "1":
                                            adicionar_tarefa()
                                            elif opcao == "2":
                                                listar_tarefas()
                                                elif opcao == "3":
                                                    remover_tarefa()
                                                    elif opcao == "4":
                                                        print("Saindo do programa...")
                                                        break
                                                        else
                                                        print("Opção inválida.")