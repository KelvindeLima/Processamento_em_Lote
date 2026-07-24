# Projeto - Processamento em Lote (Batch)

Este projeto processa um arquivo JSONL de clubes e jogadores de futebol e gera dois arquivos CSV:
- `clubs.csv` com dados dos clubes
- `players.csv` com dados dos jogadores

## O que o projeto faz e suas  regras de négocios 

O script lê cada linha do arquivo JSONL, valida o JSON e aplica estas regras:
- processa apenas clubes com `championship` igual a `SERIE A` ou `SERIE B`
- converte datas para o formato `YYYY-MM-DD`
- normaliza listas de cores para uma string separada por `|`
- gera uma linha no CSV de clubes e linhas no CSV de jogadores associadas ao clube

## Componentes principais

- `batch.py` - código principal que realiza a organização do JSONL por meio das regras definidas e grava os CSVs
- `run_batch.bat` - atalho para executar no Windows
- `run_batch.sh` - atalho para executar no Linux/macOS

## Estrutura esperada do arquivo de entrada

O arquivo deve ser JSONL, ou seja, cada linha é um JSON independente.
O script espera campos como:
- `club_id`
- `name`
- `championship`
- `founding_date`
- `city`
- `state`
- `country`
- `stadium`
- `president`
- `nickname`
- `colors` (lista)
- `players` (lista de objetos com `player_id`, `name`, `age`, `goals`, `debut_date`, `position`, `shirt_number`)

## Como executar

### Usando Python diretamente

No terminal, rode:

### No Windows
```cmd
python batch.py
```
### No Linux/macOS
```bash
python3 batch.py
```

Depois, informe o caminho do arquivo JSONL quando solicitado. Neste projeto, o arquivo de teste  `sample_clubes.jsonl` sample_clubes.jsonl está na pasta  `/files`

### Usando o script de lote no Windows

```cmd
run_batch.bat
```

### Usando o script de lote no Linux/macOS

```bash
./run_batch.sh
```

## Resultado

O script gera dois arquivos no mesmo diretório do projeto:
- `clubs.csv`
- `players.csv`

## Requisitos

- Python 3
- Nenhuma biblioteca externa é necessária, apenas pacotes da biblioteca padrão (`json`, `csv`, `datetime`)

## Dicas

- Informe o caminho sem aspas ao responder o `input()` no terminal.
- Se o caminho contiver espaços, use aspas no terminal apenas quando executar o script, não na entrada do `input()`.
- Exemplos válidos:
  - `C:\Users\user\Documentos\sample_clubes.json`
  - `/home/usuario/sample_clubes.json`

