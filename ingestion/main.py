import os
import json
import psycopg2
import paho.mqtt.client as mqtt
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    host=os.getenv("POSTGRES_HOST"),
    port=int(os.getenv("POSTGRES_PORT")),
    database=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)
print("Conectado ao banco de dados")

print("HOST:", os.getenv("MQTT_HOST"))
print("PORT:", os.getenv("MQTT_PORT"))
print("USER:", os.getenv("MQTT_USER"))

def on_connect(client, userdata, flags, reason_code, properties):
    print("Conectado com código:", reason_code)
    client.subscribe("ECOPLUS/EX-001/dados")

def on_message(client, userdata, msg):
    print("TOPICO:", msg.topic)

    try: 
        payload = msg.payload.decode()
        dados = json.loads(payload)

        maquina_id = dados.get("maquina_id")
        datahora = dados.get("datahora")
        ligada = dados.get("ligada")
        operacao = dados.get("operacao")
        manutencao_corretiva = dados.get("manutencao_corretiva")
        manutencao_preventiva = dados.get("manutencao_preventiva")
        pecas_boas = dados.get("pecas_boas")
        pecas_ruins = dados.get("pecas_ruins")
        tensao = dados.get("tensao")
        corrente = dados.get("corrente")
        fp = dados.get("fp")
        potencia_ativa = dados.get("potencia_ativa")
        energia_ativa = dados.get("energia_ativa")


        print("máquina:", maquina_id)
        print("hora:", datahora)
        print("ligada:", ligada)
        print("operacao:", operacao)
        print("manutenção_corretiva:", manutencao_corretiva)
        print("manutenção_preventiva:", manutencao_preventiva)
        print("peças_boas:", pecas_boas)
        print("peças_ruins:", pecas_ruins)
        print("tensão:", tensao)
        print("corrente:", corrente)
        print("fp:", fp)
        print("potência_ativa:", potencia_ativa)
        print("energia_ativa:", energia_ativa)

        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO dados_maquina (
                    maquina_id, datahora, ligada, operacao, manutencao_corretiva,
                    manutencao_preventiva, pecas_boas, pecas_ruins, tensao, corrente,
                    fp, potencia_ativa, energia_ativa
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                maquina_id, datahora, ligada, operacao, manutencao_corretiva, 
                manutencao_preventiva, pecas_boas, pecas_ruins, tensao, corrente,
                fp, potencia_ativa, energia_ativa
            ))
            conn.commit()
            print("Dados inserido no banco")

    except Exception as e:
        print("Erro ao processar mensagem:", e)
        conn.rollback()

client = mqtt.Client(callback_api_version=mqtt.CallbackAPIVersion.VERSION2)

client.on_connect = on_connect
client.on_message = on_message

mqtt_host = os.getenv("MQTT_HOST")
mqtt_port = int(os.getenv("MQTT_PORT"))
mqtt_user = os.getenv("MQTT_USER")
mqtt_pass = os.getenv("MQTT_PASS")

client.username_pw_set(mqtt_user, mqtt_pass)

client.connect(mqtt_host, mqtt_port)

client.loop_forever()