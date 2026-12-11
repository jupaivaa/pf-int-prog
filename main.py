import lib

while True:
    print("==============// AUDIOBOX //===============")
    opcoes = ["Baixar áudio","Listar áudios","Pesquisar áudio",
              "Editar áudio","Excluir áudio","Criar playlist",
              "Listar playlists","Adicionar áudio a playlist",
              "Retirar áudio da playlist","Excluir playlist"]
    for i in range(len(opcoes)):
        print( i + 1, "-", opcoes[i])
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        lib.baixar_audio()
    elif opcao == "2":
        lib. listar_audios()
    elif opcao == "3":
        lib.pesquisar_audio()
    elif opcao == "4":
        lib.editar_audio()
    elif opcao == "5":
        lib.excluir_audio()
    elif opcao == "6":
        lib.criar_playlist()
    elif opcao == "7":
        lib.listar_playlists()
    elif opcao == "8":
        lib.add_audioplay()
    elif opcao == "9":
        lib.retirar_audioplay()     
    elif opcao == "10":
        lib.excluir_playlist()
    elif opcao == "0":
        print("Obrigado por usar o AudioBox!")
        break
    else:
        print("Opção inválida! Tente novamente.")