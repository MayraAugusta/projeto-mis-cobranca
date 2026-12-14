-- Total de títulos
SELECT COUNT(*) AS titulos
FROM cobranca_mis;

-- Recuperação por canal de contato
SELECT canal_contato,
       COUNT(*) AS titulos,
       SUM(valor_original) AS total_original,
       SUM(valor_recuperado) AS total_recuperado,
       ROUND(100 * SUM(valor_recuperado) / SUM(valor_original), 2) AS taxa_recuperacao
FROM cobranca_mis
GROUP BY canal_contato
ORDER BY taxa_recuperacao DESC;

-- Carteira por status de pagamento
SELECT status_pagamento,
       COUNT(*) AS titulos,
       SUM(valor_original) AS total_original
FROM cobranca_mis
GROUP BY status_pagamento
ORDER BY total_original DESC;

-- Motivos de negativa
SELECT motivo_negativa,
       COUNT(*) AS titulos
FROM cobranca_mis
WHERE status_pagamento = 'Negado'
GROUP BY motivo_negativa
ORDER BY titulos DESC;
