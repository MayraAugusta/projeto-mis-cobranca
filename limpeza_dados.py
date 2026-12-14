import pandas as pd

# 1. EXTRAÇÃO (Extract)
# Lê o arquivo bruto gerado anteriormente
df = pd.read_csv('base_cobranca_mis.csv', sep=';', decimal=',', encoding='utf-8-sig')

print("--- DIAGNÓSTICO INICIAL ---")
print(f"Total de linhas originais: {len(df)}")
print(f"Linhas duplicadas encontradas: {df.duplicated().sum()}")
print("\nValores nulos por coluna:")
print(df.isnull().sum())

# 2. TRANSFORMAÇÃO E LIMPEZA (Transform)

# a) Remover possíveis registros duplicados baseados no ID do título
df = df.drop_duplicates(subset=['id_titulo'], keep='first')

# b) Padronizar textos (remover espaços extras nas pontas e uniformizar caixa)
colunas_texto = ['status_pagamento', 'motivo_negativa', 'canal_contato', 'operador_id']
for col in colunas_texto:
    df[col] = df[col].astype(str).str.strip()

# c) Tratar valores nulos ou 'nan' em motivo_negativa
df['motivo_negativa'] = df['motivo_negativa'].replace({'nan': 'N/A', 'None': 'N/A', '': 'N/A'})
df['motivo_negativa'] = df['motivo_negativa'].fillna('N/A')

# d) Garantir tipagem correta (Datas e Números)
df['data_vencimento'] = pd.to_datetime(df['data_vencimento'], errors='coerce')
df['valor_original'] = pd.to_numeric(df['valor_original'], errors='coerce').fillna(0.0)
df['valor_recuperado'] = pd.to_numeric(df['valor_recuperado'], errors='coerce').fillna(0.0)

# e) Regra de qualidade: Remover linhas onde o valor original seja menor ou igual a zero
df = df[df['valor_original'] > 0]

# f) Engenharia de Atributos (Criar colunas úteis para o Power BI e SQL)
df['faixa_atraso'] = pd.cut(
    df['dias_atraso'],
    bins=[0, 30, 60, 90, 999],
    labels=['1-30 dias', '31-60 dias', '61-90 dias', '+90 dias']
)

df['status_sla'] = df['sla_atendimento_horas'].apply(
    lambda x: 'Dentro do SLA' if x <= 24 else 'Fora do SLA'
)

# 3. CARGA (Load)
# Salva a base tratada pronta para o Power BI (com vírgula) e para o PostgreSQL (com ponto)
df.to_csv('base_cobranca_tratada_pbi.csv', index=False, sep=';', decimal=',', encoding='utf-8-sig')
df.to_csv('base_cobranca_tratada_sql.csv', index=False, sep=';', decimal='.', encoding='utf-8')

print("\n--- DIAGNÓSTICO PÓS-LIMPEZA ---")
print(f"Total de linhas válidas: {len(df)}")
print("Arquivos 'base_cobranca_tratada_pbi.csv' e 'base_cobranca_tratada_sql.csv' gerados com sucesso!")
