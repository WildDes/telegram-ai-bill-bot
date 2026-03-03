# 💰 AI Expense Tracker Bot

Un bot de Telegram inteligente que utiliza **IA (Llama 3)** para categorizar gastos automáticamente a partir de mensajes de texto natural y los guarda en un archivo Excel (CSV).

## 🚀 Funcionalidades
- **Procesamiento de Lenguaje Natural:** Entiende frases como "Me gasté 5€ en un café".
- **Categorización Automática:** Clasifica el gasto (Comida, Transporte, etc.) sin que tú se lo digas.
- **Exportación a CSV:** Mantiene un registro local listo para abrir en Excel.

## 🛠️ Tecnologías
- **Python** (Lenguaje principal)
- **FastAPI / Telebot** (Interfaz de usuario)
- **Groq API** (Modelo Llama 3 para la IA)
- **Pandas** (Manejo de datos)

## 📦 Instalación
1. Clona el repositorio.
2. Instala las dependencias: `pip install -r requirements.txt`
3. Configura tus claves en un archivo `.env`.
4. Ejecuta: `python bot_gastos.py`