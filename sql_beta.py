import pandas as pd
import sqlite3

# Criando o Conn "Conexão com o banco de dados"
conn = sqlite3.connect('igor_associates_database.db')
c = conn.cursor() # Cursor para executar comandos SQL

# criando a tabela processos
c.execute('''CREATE TABLE IF NOT EXISTS processos (
    'No Processo' number,
    Empresa text,
    Tipo text,
    Acao text,
    Vara text,
    Fase text,
    Instancia text,
    'Data Inicial' text,
    'Data Final' text,
    'Processo Concluido' number,
    'processo Vencido' number,
    Advogado text,
    Cliente text,
    'Cpf Cliente' number,
    Descricao text)''')

# criando a tabela advogados
c.execute('''CREATE TABLE IF NOT EXISTS advogados (
    Advogado text,
    Oab number,
    Cpf number)''')

# Selecionando a tabela toda de advogados e processos
df_adv = pd.read_sql('SELECT * FROM advogados', conn)
df_proc = pd.read_sql('SELECT * FROM processos', conn)

# Escrevendo no database
conn.commit()
# Fechando conexão com database
conn.close()