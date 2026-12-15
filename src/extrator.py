import pandas as pd
import os
import sqlite3

def caminho(arquivo = None) -> str:
    """ Obtem o caminho do arquivo XLSX e retorna o caminho completo do arquivo."""
    
    try: caminho = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "xlsx")
    except Exception as e: print(f"[ERRO] - caminho do raiz do projeto não obtido: {e}")
    
    if not arquivo:
        try: arquivos = os.listdir(caminho)
        except Exception as e:  print(f"[ERRO] - não foi possivel listar os arquivos no diretório: {e}")
    
    for arq in arquivos: yield os.path.join(caminho, arq)

    

def extrair_dados_arquivo(arquivo):
    """Extrai os dados de um arquivo xlsx"""
    try:
        df = pd.read_excel(arquivo)
        return df
    except Exception as e:
        print(f"[ERRO] - problema ao ler o arquivo {arquivo}: {e}")
        return None

