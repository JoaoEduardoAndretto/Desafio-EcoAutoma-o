CREATE TABLE IF NOT EXISTS dados_maquina (
  id SERIAL PRIMARY KEY,
  maquina_id INTEGER NOT NULL,
  datahora TIMESTAMPTZ NOT NULL,
  ligada BOOLEAN,
  operacao BOOLEAN,
  manutencao_corretiva BOOLEAN,
  manutencao_preventiva BOOLEAN,
  pecas_boas INTEGER,
  pecas_ruins INTEGER,
  tensao FLOAT,
  corrente FLOAT,
  fp FLOAT,
  potencia_ativa FLOAT,
  energia_ativa FLOAT
);

CREATE INDEX IF NOT EXISTS idx_dados_maquina_datahora
  ON dados_maquina(datahora);