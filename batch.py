import json
import csv
from datetime import datetime

def formatar_data(data_str):
   
    #Converte a string para o formato yyyy-MM-dd.
    #Se não for uma data válida ou vier vazia, retorna campo vazio.
    
    if not data_str:
        return ""
    try:
        # Interpreta a data assumindo o formato esperado na regra de negócio
        data_obj = datetime.strptime(str(data_str).strip(), "%Y-%m-%d")
        return data_obj.strftime("%Y-%m-%d")
    except ValueError:
        return ""

def extrair_valor(dicionario, chave):
    
    #Extrai o valor de um dicionário de forma segura.
    #Trata campos ausentes ou nulos, convertendo-os para string vazia.
    
    valor = dicionario.get(chave)
    return "" if valor is None else valor

def processar_base_clubes(caminho_json, csv_clubes, csv_jogadores):
    print("Iniciando o processamento")
    
    cabecalho_clubes = [
        'Id do Clube', 'Nome', 'Campeonato', 'Data de Fundação', 
        'Cidade', 'Estado', 'País', 'Estádio', 'Presidente', 
        'Apelido', 'Cores'
    ]
    
    cabecalho_jogadores = [
        'Id do Clube', 'Id do Jogador', 'Nome', 'Idade', 
        'Gols', 'Data de Estreia', 'Posição', 'Número da Camisa'
    ]
    
    #Contagem de linhas lidas e registros válidos processados
    linhas_lidas = 0
    clubes_processados = 0
    jogadores_processados = 0

    # Abre todos os arquivos simultaneamente. newline='' é necessário para o módulo csv
    try:
        with open(caminho_json, 'r', encoding='utf-8') as arquivo_entrada, \
             open(csv_clubes, 'w', encoding='utf-8', newline='') as saida_clubes, \
             open(csv_jogadores, 'w', encoding='utf-8', newline='') as saida_jogadores:

            # Implementa o padrão RFC 4180
            writer_clubes = csv.writer(saida_clubes, quoting=csv.QUOTE_MINIMAL)
            writer_jogadores = csv.writer(saida_jogadores, quoting=csv.QUOTE_MINIMAL)

            writer_clubes.writerow(cabecalho_clubes)
            writer_jogadores.writerow(cabecalho_jogadores)

            for linha in arquivo_entrada:
                linhas_lidas += 1
                linha = linha.strip()
                if not linha:
                    continue
                
                #Pula a linha se o JSON tiver inconsitências, sem parar a execução
                try:
                    dados = json.loads(linha)
                except json.JSONDecodeError:
                    continue 

                # Filtro de Campeonato: Apenas Série A ou Série B - Regra de negócio
                campeonato = extrair_valor(dados, 'championship')
                if campeonato not in ['SERIE A', 'SERIE B']:
                    continue
                
                club_id = extrair_valor(dados, 'club_id')

                # Tratamento das Cores do time
                cores_lista = dados.get('colors')
                if isinstance(cores_lista, list) and cores_lista:
                    cores_formatadas = '|'.join(str(c) for c in cores_lista)
                else:
                    cores_formatadas = ""

                # ==========================================
                # ESCREVER LINHA DO CLUBE (1:1)
                # ==========================================
                linha_clube = [
                    club_id,
                    extrair_valor(dados, 'name'),
                    campeonato,
                    formatar_data(extrair_valor(dados, 'founding_date')),
                    extrair_valor(dados, 'city'),
                    extrair_valor(dados, 'state'),
                    extrair_valor(dados, 'country'),
                    extrair_valor(dados, 'stadium'),
                    extrair_valor(dados, 'president'),
                    extrair_valor(dados, 'nickname'),
                    cores_formatadas
                ]
                writer_clubes.writerow(linha_clube)
                clubes_processados += 1

                # ==========================================
                # ESCREVER LINHAS DOS JOGADORES (1:N)
                # ==========================================
                jogadores_lista = dados.get('players')
                if isinstance(jogadores_lista, list):
                    for jogador in jogadores_lista:
                        # Robustez: se o registro do jogador não for um objeto válido, ignora ele
                        if not isinstance(jogador, dict):
                            continue
                            
                        linha_jogador = [
                            club_id, # Ligação com o clube
                            extrair_valor(jogador, 'player_id'),
                            extrair_valor(jogador, 'name'),
                            extrair_valor(jogador, 'age'),
                            extrair_valor(jogador, 'goals'),
                            formatar_data(extrair_valor(jogador, 'debut_date')),
                            extrair_valor(jogador, 'position'),
                            extrair_valor(jogador, 'shirt_number')
                        ]
                        writer_jogadores.writerow(linha_jogador)
                        jogadores_processados += 1
    except FileNotFoundError:
        print(f"Erro: arquivo não encontrado: {caminho_json}")
        return
    except PermissionError:
        print(f"Erro: permissão negada ao abrir o arquivo: {caminho_json}")
        return
    #Resumo do Processamento
    print("\nResumo do Processamento:")
    print(f"- Total de linhas lidas no JSONL: {linhas_lidas}")
    print(f"- Clubes válidos exportados: {clubes_processados}")
    print(f"- Jogadores válidos exportados: {jogadores_processados}")
    print(f"- Arquivo de clubes gerado: {csv_clubes}")
    print(f"- Arquivo de jogadores gerado: {csv_jogadores}")
    
if __name__ == "__main__":
    arquivo_entrada = input("Digite o nome ou caminho do arquivo JSONL de entrada: ")

    if not arquivo_entrada.strip():
        print("Erro: O nome do arquivo não pode ficar em branco.")
    else:
        processar_base_clubes(
            caminho_json=arquivo_entrada,
            csv_clubes="clubs.csv",
            csv_jogadores="players.csv"
        )