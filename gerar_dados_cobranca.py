import csv
import random
from datetime import datetime, timedelta

random.seed(42)

n_registros = 5000
data_base = datetime(2026, 11, 30)

canais = ['WhatsApp', 'Telefone', 'E-mail', 'SMS']
operadores = [f'OP_{i:02d}' for i in range(1, 16)]
motivos_negativa = ['Saldo Insuficiente', 'Cartão Expirado', 'Dados Divergentes', 'Bloqueio Preventivo']

colunas = [
    'id_titulo', 'id_cliente', 'data_vencimento', 'dias_atraso',
    'valor_original', 'valor_recuperado', 'status_pagamento', 'motivo_negativa',
    'canal_contato', 'operador_id', 'sla_atendimento_horas'
]

with open('base_cobranca_mis.csv', mode='w', newline='', encoding='utf-8-sig') as arquivo:
    escritor = csv.writer(arquivo, delimiter=';')
    escritor.writerow(colunas)

    for i in range(1, n_registros + 1):
        id_titulo = f'TIT-{10000 + i}'
        id_cliente = f'CLI-{random.randint(1000, 3500)}'
        
        dias_atraso = random.choices(
            [random.randint(1, 30), random.randint(31, 60), random.randint(61, 90), random.randint(91, 180)],
            weights=[0.45, 0.25, 0.15, 0.15]
        )[0]
        
        data_vencimento = (data_base - timedelta(days=dias_atraso)).strftime('%Y-%m-%d')
        valor_original = round(random.uniform(80.0, 2500.0), 2)
        canal = random.choices(canais, weights=[0.40, 0.35, 0.15, 0.10])[0]
        operador = random.choice(operadores)
        
        if dias_atraso <= 30:
            status = random.choices(['Pago', 'Em Processamento', 'Negado', 'Quebra de Acordo'], weights=[0.55, 0.15, 0.15, 0.15])[0]
        elif dias_atraso <= 60:
            status = random.choices(['Pago', 'Em Processamento', 'Negado', 'Quebra de Acordo'], weights=[0.35, 0.15, 0.20, 0.30])[0]
        else:
            status = random.choices(['Pago', 'Em Processamento', 'Negado', 'Quebra de Acordo'], weights=[0.15, 0.10, 0.25, 0.50])[0]
            
        if status == 'Pago':
            desconto = random.choice([0, 0.05, 0.10]) if dias_atraso > 30 else 0
            valor_recuperado = round(valor_original * (1 - desconto), 2)
            motivo_falha = 'N/A'
        else:
            valor_recuperado = 0.0
            motivo_falha = random.choice(motivos_negativa) if status == 'Negado' else 'N/A'
            
        sla_horas = random.choices([random.randint(1, 24), random.randint(25, 72)], weights=[0.78, 0.22])[0]
        
        # Formata os valores decimais com vírgula para facilitar no Power BI em português
        valor_orig_str = str(valor_original).replace('.', ',')
        valor_rec_str = str(valor_recuperado).replace('.', ',')
        
        escritor.writerow([
            id_titulo, id_cliente, data_vencimento, dias_atraso,
            valor_orig_str, valor_rec_str, status, motivo_falha, canal, operador, sla_horas
        ])

print("Arquivo 'base_cobranca_mis.csv' gerado com sucesso sem bibliotecas externas!")
