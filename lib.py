import os 
import subprocess
import csv
#deus proteja esse código, q essa bomba funcione mds

def carregar_dados():
    if not os.path.exists("dados/audios.csv"):
        with open ("dados/audios.csv", "w", newline="") as arq:
            escritor = csv.writer(arq)
            escritor.writerow(["ID", "Titulo", "Artista", "Genero", "Formato", "Duracao", "Nota", "Favorito", "Arquivo"])
    audios = []
    with open("dados/audios.csv", "r", newline="") as arq:
        leitor = csv.reader(arq)
        
        for linha in leitor:
            if len(linha) == 8:
                linha.append("")
            
            audios.append(linha)
    return audios


def salvar_dados(audios):
    with open("dados/audios.csv", "w", newline="") as arq:
        escritor = csv.writer(arq)
        escritor.writerows(audios)
        
def gerar_id():
    audios = carregar_dados()
    maior_id = 0
    contador = 0
    
    for linha in audios:
        if contador == 0:
            contador += 1
        else:
            if int(linha[0]) > maior_id:
                maior_id = int(linha[0])
                
            contador += 1
    return maior_id + 1

def registrar_audio(id_audio, titulo, artista, genero, formato, duracao, nota, arquivo):

    if nota >= 4.5:
        favorito = "Sim"
    else:
        favorito = "Não"

    novo_audio = [str(id_audio), titulo, artista, genero, formato, duracao, nota, favorito, arquivo]

    audios = carregar_dados()
    audios.append(novo_audio)
    salvar_dados(audios)


def baixar_audio():
    link = input("Digite o link do áudio que deseja baixar: ")
    formatos = ["mp3", "wav", "m4a", "flac", "opus"]
    print("Formatos disponíveis: ")
    print("1 - MP3\n2 - WAV\n3 - M4A\n4 - FLAC\n5 - OPUS")
    
    opcao = input("Escolha o formato: ")
    
    while opcao not in ["1", "2", "3", "4", "5"]:
        
        print("Opção inválida! Tente novamente.")
        opcao = input("Escolha o formato: ")
    
    formato = formatos[int(opcao) - 1]
    if not os.path.exists("audios"):
        os.mkdir("audios")
    id_audio = gerar_id()
    caminho = "audios/audio_" + str(id_audio) + ".%(ext)s" #.%(ext)s significa
    
    resultado = subprocess.run(["yt-dlp", "-x", "--audio-format", formato, "-o", caminho, link])
    if resultado.returncode != 0:
        print("Não foi possível baixar o áudio.")
        return
    
    
    arquivo = "audios/audio_" + str(id_audio) + "." + formato
    if not os.path.exists(arquivo):
        print("O arquivo não foi encontrado após download.")
        return #esses returns "vazios" servem para a função terminar imediatamente e não ficar rodando infinitamente procurando ou registrando algo q n existe ok
    print("Download concluído com sucesso!")
    
    titulo = input("Digite o titulo: ")
    artista = input("Digite o artista: ")
    genero = input("Digite o genero: ")
    duracao = input("Digite a duracao (ex: 3:24): ")
    nota = float(input("Digite uma nota de 1 a 5: "))
    
    while nota < 1 or nota > 5:
        print("Nota inválida! Digite omente números de 1 a 5. ")
        nota = float(input("Nova nota de 1 a 5: "))
    
    registrar_audio(id_audio, titulo, artista, genero, formato, duracao, nota, arquivo)
    print("Áudio registrado com sucesso!")
        
        
        
def listar_audios():
    audios = carregar_dados()

    print("=========== BIBLIOTECA DE ÁUDIOS ===========")
    print("ID | Título | Artista | Gênero | Formato | Duração | Nota | Favorito | Arquivo")
    print("-----//-----~-----//-----~-----//-----~-----//-----~-----//-----")
    
    contador = 0
    for linha in audios:
        if contador == 0:
            contador += 1
        else:
            print(linha[0], "|", linha[1], "|", linha[2], "|", linha[3], "|", linha[4], "|", linha[5], "|", linha[6], "|", linha[7], "|", linha[8])
            contador += 1

    if contador == 1:
        print("Nenhum áudio cadastrado.")
            

def pesquisar_audio():
    titulo_pesquisa = input("Digite o título da música que deseja pesquisar: ")
    audios = carregar_dados()
    encontrado = False

    for linha in audios:
        if linha[0] != "ID" and linha[1].upper() == titulo_pesquisa.upper():
            print("Áudio encontrado:")
            print("ID | Título | Artista | Gênero | Formato | Duração | Nota | Favorito | Arquivo")
            print("-----//-----~-----//-----~-----//-----~-----//-----~-----//-----")
            print(linha[0], "|", linha[1], "|", linha[2], "|", linha[3], "|", linha[4], "|", linha[5], "|", linha[6], "|", linha[7], "|", linha[8])
            encontrado = True

    if encontrado == False:
        print("Áudio não encontrado.")
            
def editar_audio():
    id_pesquisa = input("Digite o ID do áudio que deseja editar: ")
    encontrado = False
    audios = carregar_dados()
    contador = 0
    
    for linha in audios:
        if contador == 0:
            contador += 1
        else:
            if linha[0] == id_pesquisa:
                posicao = contador
                encontrado = True
            contador += 1
    if encontrado == False:
        print("Áudio não encontrado.")
    else:
        print("Áudio encontrado! Digite os novos dados:")
        titulo = input("Novo título: ") 
        artista = input("Novo artista: ")
        genero = input("Novo gênero: ")
        formato = input("Novo formato:  ")
        duracao = input("Nova duração: ")
        nota = float(input("Nova nota de 1 a 5: "))
        
        while nota < 1 or nota > 5:
            print("Nota inválida! Digite omente números de 1 a 5. ")
            nota = float(input("Nova nota de 1 a 5: "))
            
        if nota >= 4.5:
            favorito = "Sim"
        else:
            favorito = "Não"
            
        arquivo = audios[posicao][8]
        formato_antigo = audios[posicao][4]
        
        if arquivo != "" and formato != formato_antigo:  #mariajuliapaivaalexandre pplmrds se lembre que esse "if arquivo != "" "" é pra não tentar converter arquivo se ele não existir
            novo_arquivo = "audios/audio_" + id_pesquisa + "." + formato
            
            resultado = subprocess.run(["ffmpeg", "-y", "-i", arquivo, novo_arquivo])
            if resultado.returncode == 0:
                os.remove(arquivo)
                arquivo = novo_arquivo
            else:
                print("Não foi possível converter o arquivo de áudio. Formato antigo mantidp.")
                formato = formato_antigo
        
        audios[posicao] = [id_pesquisa, titulo, artista, genero, formato, duracao, nota, favorito, arquivo]
        salvar_dados(audios)
        print("Áudio editado com sucesso!")
        
#função de excluir áudio, criar playlist/pasta, e talvez outra se tallys sugerir. Próxima a ser criada tem que ser a de excluir!!

def excluir_audio():
    id_pesquisa = input("Digite o ID do áudio que deseja excluir: ")
    audios = carregar_dados()
    encontrado = False
    contador = 0
    
    for linha in audios:
        if contador == 0:
            contador += 1
        else:
            if linha[0] == id_pesquisa:
                posicao = contador
                encontrado = True
            contador += 1
    if encontrado == False:
        print("Áudio não encontrado.")
    else:
        arquivo = audios[posicao][8]
        if arquivo != "" and os.path.exists(arquivo):
            os.remove(arquivo)
        audios.pop(posicao)
        salvar_dados(audios)
        playlists = carregar_playlists()
        playlists_atualizadas = []
        
        for linha in playlists:
            if linha[0] == "nome_playlist":
                playlists_atualizadas.append(linha)
            elif linha [1] != id_pesquisa:
                playlists_atualizadas.append(linha)
            
        salvar_playlists(playlists_atualizadas)
        print("Áudio excluído com sucesso!")




#--------------------PLAYLISTS!!-------------------- #
def carregar_playlists(): #aq ela abre e transforma as linha em matriz
    if not os.path.exists("dados/playlists.csv"):
        with open("dados/playlists.csv", "w", newline ="") as arq:
            escritor = csv.writer(arq)
            escritor.writerow(["nome_playlist", "id_audio"])
    playlists = []
    
    with open("dados/playlists.csv", "r", newline="") as arq:
        leitor = csv.reader(arq)
        
        for linha in leitor:
            playlists.append(linha)
            
    return playlists



def salvar_playlists(playlists): #aq ela tá gravando tudo, a matriz q ela recebeu no csv viu lesada
    with open("dados/playlists.csv", "w", newline="") as arq:
        escritor = csv.writer(arq)
        escritor.writerows(playlists)
        
        
        
def criar_playlist():
    nome = input("Digite o nome da playlist: ").lower()
    playlists = carregar_playlists()
    encontrado = False
    
    for linha in playlists:
        if linha[0] == nome:
            encontrado = True
            
    if encontrado == True:
        print("Já existe uma playlist com esse nome.")
    else:
        playlist = [nome, ""]
        playlists.append(playlist)
        salvar_playlists(playlists)
        print("Playlist criada com sucesso!")
        
        
def listar_playlists():
    playlists = carregar_playlists()
    audios = carregar_dados()
    contador = 0
    nomes_exibidos = []
    print("=========== MINHAS PLAYLISTS ===========")
    print("-----//-----~-----//-----~-----//-----~-----//-----")
    for linha in playlists:
        if contador == 0:
            contador += 1
        else:
            nome = linha[0] #isso aq é o nome da playlist viu n é de musica nao
            if nome not in nomes_exibidos:
                nomes_exibidos.append(nome)
                print("\nPlaylist:", nome)
                encontrou_audio = False
                for item in playlists:
                    if item[0] == nome and item[1] != "":
                        for audio in audios:
                            if audio[0] == item[1]:
                                print("-", audio[1])
                                encontrou_audio = True
                if encontrou_audio == False:
                    print("Nenhum áudio nessa playlist.")


def add_audioplay():
    audios = carregar_dados()
    playlists = carregar_playlists()
    nome = input("Digite o nome da playlist: ").lower()
    encontrou_playlist = False
    for linha in playlists:
        if linha[0] == nome:
            encontrou_playlist = True
    if encontrou_playlist == False:
        print("Playlist não encontrada.")
        return
    id_audio = input("Digite o ID do áudio que deseja adicionar: ")
    
    encontrou_audio = False
    for linha in audios:
        if linha[0] == id_audio:
            encontrou_audio = True
    
    if encontrou_audio == False:
        print("Áudio não encontrado.")  
        return
    repetido = False
    
    for linha in playlists:
        if linha[0] == nome and linha[1] == id_audio:
            repetido = True
    if repetido == True:
        print("Esse áudio já está na playlist.")
    else:
        playlists_atualizadas = []
        for linha in playlists:
            if linha[0] == "nome_playlist":
                playlists_atualizadas.append(linha)
            elif linha[0] != nome or linha[1] != "":
                playlists_atualizadas.append(linha)
        playlists_atualizadas.append([nome, id_audio])
        salvar_playlists(playlists_atualizadas)
        print("Áudio adicionado a playlist!")
        
        
def retirar_audioplay():
    nome = input("Digite o nome da playlist: ").lower()
    id_audio = input("Digite o ID do audio que deseja retirar: ")
    playlists = carregar_playlists()
    encontrou_playlist = False
    encontrou_audio = False
    
    for linha in playlists:
        if linha[0] == nome:
            encontrou_playlist = True
        if linha [0] == nome and linha[1] == id_audio:
            encontrou_audio = True
    if encontrou_playlist == False:
        print("Playlist não encontrada.")
    elif encontrou_audio == False:
        print("Esse áudio não está na playlist.")
    else:
        playlists_atualizadas = []
        for linha in playlists:
            if linha[0] == "nome_playlist":
                playlists_atualizadas.append(linha)
            elif linha[0] != nome or linha[1] != id_audio:
                playlists_atualizadas.append(linha)
        resta_audio = False  #essa var é pra verificar se ainda existe algum áudio restante na playlist
        for linha in playlists_atualizadas:
            if linha[0] == nome and linha[1] != "":
                resta_audio = True
        if resta_audio == False:
            playlists_atualizadas.append([nome, ""])
        
        salvar_playlists(playlists_atualizadas)
        print("Áudio retirado da playlist!")


def excluir_playlist():
    nome = input("Digite o nome da playlist que deseja excluir: ").lower()
    playlists = carregar_playlists()
    encontrou = False
    playlists_atualizadas = []
    
    for linha in playlists:
        if linha[0] == "nome_playlist":
            playlists_atualizadas.append(linha) #tá mantendo o cabeçalho do csv
        elif linha[0] == nome:
            encontrou = True
        else:
            playlists_atualizadas.append(linha)
            
    if encontrou == False:
        print("Playlist não encontrada. ")
    else:
        salvar_playlists(playlists_atualizadas)
        print("Playlist excluída com sucesso!")