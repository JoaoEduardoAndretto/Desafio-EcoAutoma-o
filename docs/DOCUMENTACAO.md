# Documentação - Desafio EX-001

## O que foi feito?

Criei um dashboard no Grafana que monitora 6 KPIs de uma máquina usando dados em tempo real:

1. **Disponibilidade** - % de tempo que a máquina esteve ligada e operando
2. **Performance** - Peças produzidas vs meta (100 peças/hora)
3. **Qualidade** - % de peças boas
4. **OEE** - Eficiência geral (Disponibilidade × Performance × Qualidade)
5. **Total de Peças** - Soma de tudo que foi produzido
6. **Peças Defeituosas** - Soma das peças ruins

---

## Como foi feito?

1. **Python** - Recebe dados do MQTT e guarda no banco
2. **PostgreSQL** - Banco de dados com os dados das máquinas
3. **Grafana** - Mostra os gráficos com os dados
---

## O Dashboard tem:

- 6 painéis com os KPIs
- Gráficos do tipo Gauge e Stat
- Atualiza em tempo real conforme novos dados chegam
- Time picker para escolher período

## Resultado Final

### Dashboard

#### Últimos 5 minutos
![Dashboard](docs/dashboard.png)

#### Últimos 15 minutos
![Dashboard1](docs/dashboard1.png)

#### Últimos 30 minutos
![Dashboard2](docs/dashboard2.png)


### Arquivo JSON

O dashboard pode ser importado usando o arquivo:

`grafana/dashboards/dashboard_oee.json`