import telebot
from groq import Groq
import pandas as pd 
import os
from dotenv import load_dotenv

# 1. Cargar configuración
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# 2. Inicializar clientes
bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = Groq(api_key=GROQ_API_KEY)
FILE_NAME = "mis_gastos.csv"

# 3. Función de IA
def procesar_gasto_con_ia(texto):
    prompt = f"Extrae monto, moneda y categoria de: {texto}. Responde solo: monto|moneda|categoria"
    
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )
    # IMPORTANTE: El return debe devolver el texto limpio
    return completion.choices[0].message.content.strip()

# 4. Manejador de mensajes 
@bot.message_handler(func=lambda message: True)
def registrar_gastos(message):
    try: # <--- IMPORTANTE: Iniciamos el intento
        respuesta_ia = procesar_gasto_con_ia(message.text)
        monto, moneda, categoria = respuesta_ia.split("|")
        
        nuevo_gasto = {
            "Concepto": message.text, 
            "Monto": monto, 
            "Moneda": moneda,
            "Categoria": categoria
        }
        
        df = pd.DataFrame([nuevo_gasto])
        df.to_csv(FILE_NAME, mode='a', index=False, header=not os.path.exists(FILE_NAME))
        
        bot.reply_to(message, f"✅ Registrado: {monto} {moneda} en {categoria}")
        
    except Exception as e:
        print(f"Error detectado: {e}") 
        bot.reply_to(message, "❌ NO entendí el gasto. Prueba con algo como: 5 euros en uñas")
   
print("Bot en marcha... Prueba a escribirle en Telegram.")
bot.polling()