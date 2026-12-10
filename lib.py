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
        favorito = "Nao"

    novo_audio = [str(id_audio), titulo, artista, genero, formato, duracao, nota, favorito, arquivo]

    audios = carregar_dados()
    audios.append(audio)
    salvar_dados(audios)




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
            
            resultado = subprocess.run(["ffmpeg", "-i", arquivo, novo_arquivo])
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
            if linha[0] == "nome_playlist"
                playlists_atualizadas.append(linha)
            elif linha [1] != id_pesquisa:
                playlists_atualizadas.append(linha)
            
        salvar_playlists(playlists_atualizadas)
        print("Áudio excluído com sucesso!")

def baixar_audio():
    #fazer dps, tenho q pesquisar mais como integrar o yt-dlp aqui
    return "tá em andamento viu demetrios, nao zera minha nota ainda pfv obg"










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
    nome = input("Digite o nome da playlist: ")
    playlists = carregar_playlists()
    encontrado = False
    
    for linha in playlists:
        if linha[0] == nome:
            encontrado = True
            
    if encontrado == True:
        print("Já existe uma playlist com esse nome! Presta atenção!")
    else:
        playlist = [nome, ""]
        playlists.append(playlist)
        salvar_playlists(playlists)
        print("Playlist criada com sucesso!")
        
        
def listar_playlists():
    playlists = carregar_playlists()
    audios = carregar_dados()
    contador = 0
    print("=========== MINHAS PLAYLISTS ===========")
    print("-----//-----~-----//-----~-----//-----~-----//-----")
    for linha in playlists:
        if contador == 0:
            contador += 1
        else:
            nome = linha[0] #isso aq é o nome da playlist viu n é de musica nao
            id_audio = linha[1] #id do audio da linha
            print("\nPlaylist:", nome)
            
            encontrou_audio = False
            for audio in audios:
                if audio[0] == id_audio:
                    print("-", audio[1])
                    encontrou_audio = True
            if encontrou_audio == False:
                print("Nenhum áudio nessa playlist.")
    return "tô salvando aqui só, calmai"

criar_playlist() #funciona bixo véi 

def adicionar_audioplay():
    audios = carregar_dados()
    playlists = carregar_playlists()
    return "salvandooo"











# def cadastrar_audio():
    #id_audio = gerar_id()
    
    #titulo = input("Digite o título da música: ")
    #artista = input("Digite o artista: ")
    #genero = input("Digite o gênero: ")
    #duracao = input("Digite a duração da música (ex: 3:24): ")
    #nota = float(input("Dê uma nota de 1 a 5 estrelas (notas >= 4.5 são favoritas): "))
    #formato = input("Digite o formato do arquivo de áudio (ex: mp3, wav, etc.): ")

    #if nota >= 4.5:
        #favorito = "Sim"
    #else:
        #favorito = "Não"
        
    #arquivo = ""  #esse cara aq ta com string vazia pq o

    #audio = [id_audio, titulo, artista, genero, formato, duracao, nota, favorito, arquivo]

    #with open("dados/audios.csv", "a", newline="") as arq:
        #escritor = csv.writer(arq)
        #escritor.writerow(audio)

    