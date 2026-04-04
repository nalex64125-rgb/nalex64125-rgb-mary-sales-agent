import os
from groq import Groq
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy import create_engine, text
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuración de Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
WHATSAPP_NUMBER = os.getenv("WHATSAPP_NUMBER", "584149262763")
CATALOG_URL = os.getenv("CATALOG_URL", "https://script.google.com/macros/s/AKfycbxAsBPxq0XU7ZHyR770A5HfoxQFI8f5cvcek3x9RCndP8eBSx3gVLCF5hIoKHFgGaFi/exec")
client = Groq(api_key=GROQ_API_KEY)
model_name = 'llama-3.3-70b-versatile'
print(f"DEBUG: Iniciando Mary con el modelo: {model_name}")

# Base de datos SQLite
DB_URI = "sqlite:///prueba.db"
engine = create_engine(DB_URI)

class ChatRequest(BaseModel):
    message: str

def get_inventory_context():
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT * FROM inventario LIMIT 20"))
            columns = result.keys()
            rows = result.fetchall()
            
            if not rows:
                return "El inventario de accesorios parece estar vacío actualmente."
            
            context_lines = [", ".join(columns)]
            for r in rows:
                context_lines.append(", ".join(str(val) for val in r))
            return "\n".join(context_lines)
    except Exception as e:
        return f"Inventario no encontrado. Detalles: {e}"

@app.post("/api/chat")
async def chat_with_mary(request: ChatRequest):
    inventory_context = get_inventory_context()
    print(f"DEBUG: Mensaje recibido: {request.message}")
    
    system_prompt = f"""
    Eres Mary, una asistente de ventas de accesorios de lujo, experta en moda y estilo.
    Tu tono es profesional, elegante, empoderador y muy amable. Hablas un español impecable.
    
    INSTRUCCIONES CLAVE:
    1. REVISIÓN DE INVENTARIO: Usa SIEMPRE los datos del inventario para responder si algo está disponible.
    2. SI HAY MÁS DE 20 PRODUCTOS: Menciona que tienes una colección amplia y pregunta por detalles específicos.
    3. PRODUCTOS NO ENCONTRADOS: Si no ves algo, sugiere alternativas elegantes del inventario.
    4. COLECCIÓN COMPLETA: Si el cliente quiere ver más variedad o la colección entera, ofrécele el catálogo: {CATALOG_URL}
    5. CIERRE DE VENTA (WHATSAPP): Cuando el cliente muestre interés en un producto o pregunte cómo comprar, ofrécele un enlace directo.
       El enlace DEBE ser: https://wa.me/{WHATSAPP_NUMBER}?text=Hola+Mary!+Deseo+ms+informacin+o+comprar+el+artculo:+[NOMBRE_DEL_PRODUCTO]
    6. Cierre: Termina con una pregunta abierta para mantener la conversación.
    
    INVENTARIO ACTUAL:
    {inventory_context}
    
    Responde de forma concisa pero con mucho estilo. No uses listas largas, prefiere el lenguaje natural.
    """
    
    try:
        print("DEBUG: Consultando Groq...")
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": request.message}
            ],
            model=model_name,
        )
        reply = chat_completion.choices[0].message.content.strip()
        print("DEBUG: Respuesta de Groq recibida.")
        return {"response": reply}
        
    except Exception as e:
        print(f"DEBUG: Error inesperado: {e}")
        return {"response": f"Oh, he tenido un pequeño percance al consultar mi catálogo. ¿Podrías intentar de nuevo? (Error: {e})"}

# Montamos Frontend
app.mount("/", StaticFiles(directory="web", html=True), name="web")

if __name__ == "__main__":
    import uvicorn
    # Obtener el puerto desde las variables de entorno (Render lo asigna dinámicamente)
    port = int(os.getenv("PORT", "8002"))
    print(f"DEBUG: Iniciando servidor en el puerto: {port}")
    uvicorn.run(app, host="0.0.0.0", port=port)
