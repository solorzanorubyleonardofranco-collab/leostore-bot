import os
import threading
from flask import Flask
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "AQUI_PON_TU_TOKEN_DEL_BOT"

# --- PAGINITA PARA RENDER GRATIS ---
app_web = Flask(__name__)

@app_web.route('/')
def home():
    return "LEO7 STORE BOT ACTIVO"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app_web.run(host="0.0.0.0", port=port)
# ------------------------------------

PRODUCTOS = {
    "AIMBOT": {"nombre": "AIMBOT", "precio": "500 diamantes"},
    "MODIFICACION_VIP": {"nombre": "MODIFICACIÓN VIP", "precio": "1000 diamantes"},
    "MODIFICACION_VIP2": {"nombre": "MODIFICACIÓN VIP²🎯", "precio": "500 diamantes"},
    "MODIFICACION_VIP3": {"nombre": "MODI³ 👑", "precio": "300 diamantes"},
    "MODIFICACION_IPHONE": {"nombre": "MODIFICACIÓN IPHONE", "precio": "600 diamantes"},
    "PANEL_AUX": {"nombre": "PANEL AUXILIAR VIP🖱️", "precio": "1000 diamantes"},
    "ATAJOS": {"nombre":
