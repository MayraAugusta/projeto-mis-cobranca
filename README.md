# Eficiência de Cobrança e Recuperação de Crédito (MIS)

Projeto de portfólio com o fluxo completo de dados de uma operação de cobrança: geração, limpeza, armazenamento e visualização.

> Os dados são **fictícios**, gerados aleatoriamente para estudo. Os resultados não representam uma empresa real.

![Dashboard](dashboard.jpeg)

![Insights](insights.jpeg)

## Objetivo

Acompanhar a carteira em cobrança, o valor recuperado e o cumprimento do SLA de atendimento (até 24 horas), comparando canais, faixas de atraso, status de pagamento e motivos de negativa.

## Etapas

1. **Geração dos dados** (`gerar_dados_cobranca.py`): 5.000 títulos em CSV.
2. **Limpeza** (`limpeza_dados.py`, com pandas): duplicados, padronização de textos, tipos de dados e criação das colunas `faixa_atraso` e `status_sla`.
3. **Banco de dados** (PostgreSQL): carga da base e análise em SQL.
4. **Dashboard** (Power BI): indicadores em DAX, gráficos e filtros por canal e SLA.

## Principais indicadores

| Indicador | Resultado |
|---|---|
| Carteira total | R$ 6,48 milhões |
| Total recuperado | R$ 2,44 milhões |
| Taxa de recuperação | 37,65% |
| Quebra de acordo (em quantidade de títulos) | 28,94% |
| Atendimentos dentro do SLA | 78,32% |

## Leituras da análise

- A proporção recuperada é menor nas faixas de atraso mais longas.
- Telefone (38,95%) e e-mail (38,41%) têm as maiores taxas de recuperação; SMS tem a menor (34,05%).
- Cartão expirado é o motivo de negativa mais frequente (248 títulos).

## Ferramentas

Python, pandas, PostgreSQL, SQL, Power BI e DAX.
