import os
import subprocess
import csv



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
    ultimo_id = 0
    
    with open("dados/audios.csv", "r", newline="") as arq:
        leitor = csv.reader(arq)
        
        contador = 0
        
        for linha in leitor:
            if contador == 0:
                contador += 1
            else:
                if int(linha[0]) > ultimo_id:
                    ultimo_id = int(linha[0])
                
                contador += 1
    return ultimo_id + 1


def cadastrar_audio():
    id_audio = gerar_id()
    
    titulo = input("Digite o título da música: ")
    artista = input("Digite o artista: ")
    genero = input("Digite o gênero: ")
    duracao = input("Digite a duração da música (ex: 3:24): ")
    nota = float(input("Dê uma nota de 1 a 5 estrelas (notas >= 4.5 são favoritas): "))
    formato = input("Digite o formato do arquivo de áudio (ex: mp3, wav, etc.): ")

    if nota >= 4.5:
        favorito = "Sim"
    else:
        favorito = "Não"
        

    audio = [id_audio, titulo, artista, genero, formato, duracao, nota, favorito]

    with open("dados/audios.csv", "a", newline="") as arq:
        escritor = csv.writer(arq)
        escritor.writerow(audio)


def listar_audios():
    with open("dados/audios.csv", "r", newline="") as arq:
        leitor = csv.reader(arq)
        
        contador = 0
        print("=========== BIBLIOTECA DE ÁUDIOS ===========")
        print("ID | Título | Artista | Gênero | Formato | Duração | Nota | Favorito")
        print("---------------------------------------------")
        
        for linha in leitor:
            if contador == 0:
                contador += 1
            else:
                print(linha[0], "|", linha[1], "|", linha[2], "|", linha[3], "|", linha[4], "|", linha[5], "|", linha[6], "|", linha[7])
                contador += 1

        if contador == 1:
            print("Nenhum áudio cadastrado.")
            

def pesquisar_audio():
    titulo_pesquisa = input("Digite o título da música que deseja pesquisar: ")

    with open("dados/audios.csv", "r", newline="") as arq:
        leitor = csv.reader(arq)
        contador = 0
        encontrado = False

        for linha in leitor:
            if contador == 0:
                contador += 1
            else:
                if linha[1] == titulo_pesquisa:
                    print("Áudio encontrado:")
                    print("ID | Título | Artista | Gênero | Formato | Duração | Nota | Favorito")
                    print("---------------------------------------------")
                    print(linha[0], "|", linha[1], "|", linha[2], "|", linha[3], "|", linha[4], "|", linha[5], "|", linha[6], "|", linha[7])

                    encontrado = True
                    break

                contador += 1

        if encontrado == False:
            print("Áudio não encontrado.")
            
def editar_audio():
    id_pesquisa = input("Digite o ID do áudio que deseja editar: ")
    encontrado = False
    audios = []

    with open("dados/audios.csv", "r", newline="") as arq:
        leitor = csv.reader(arq)

        contador = 0
        for linha in leitor:
            audios.append(linha)

            if contador == 0:
                contador += 1
            else:
                if linha[0] == id_pesquisa:
                    posicao = contador
                    encontrado = True

                contador += 1

        if encontrado == False:
            print("Áudio não encontrado.")

        if encontrado == True:
            print("Áudio encontrado! Digite os novos dados:")

            titulo = input("Novo título: ")
            artista = input("Novo artista: ")
            genero = input("Novo gênero: ")
            duracao = input("Nova duração (ex: 3:24): ")
            nota = float(input("Nova nota (1 a 5): "))
            formato = input("Novo formato: ")

            if nota >= 4.5:
                favorito = "Sim"
            else:
                favorito = "Não"

            audios[posicao] = [id_pesquisa, titulo, artista, genero, formato, duracao, nota, favorito]

    if encontrado == True:
        with open("dados/audios.csv", "w", newline="") as arq:
            escritor = csv.writer(arq)
            escritor.writerows(audios)

        print("Áudio editado com sucesso!")