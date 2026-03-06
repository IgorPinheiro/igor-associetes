import pandas as pd
import sqlite3

# Criando o Conn "Conexão com o banco de dados"
conn = sqlite3.connect('database.db')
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

c.execute('''CREATE TABLE IF NOT EXISTS advogados (
    Advogado text,
    Oab number,
    Cpf number)''')