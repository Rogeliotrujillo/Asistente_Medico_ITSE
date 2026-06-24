# app/state.py
import reflex as rx
import httpx
import datetime

class State(rx.State):
    pregunta: str = ""
    respuesta: str = ""
    fuentes: str = ""
    historial: list = []
    cargando: bool = False
    error: str = ""
    
    def set_pregunta(self, value: str):
        self.pregunta = value
    
    async def consultar(self):
        if not self.pregunta.strip():
            self.error = "⚠️ Escribe una pregunta."
            return
        
        self.cargando = True
        self.error = ""
        self.respuesta = ""
        self.fuentes = ""
        pregunta_actual = self.pregunta
        self.pregunta = ""
        yield
        
        try:
            async with httpx.AsyncClient(timeout=60) as client:
                response = await client.post(
                    "http://127.0.0.1:8001/consultar",
                    json={"pregunta": pregunta_actual}
                )
                if response.status_code == 200:
                    data = response.json()
                    self.respuesta = data.get("respuesta", "Sin respuesta.")
                    self.fuentes = data.get("fuentes", "No hay fuentes disponibles")
                    
                    now = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                    self.historial.insert(0, {
                        "pregunta": pregunta_actual,
                        "respuesta": self.respuesta,
                        "fuentes": self.fuentes,
                        "timestamp": now
                    })
                else:
                    self.error = f"Error HTTP: {response.status_code}"
        except httpx.ConnectError:
            self.error = "❌ No se pudo conectar al servidor."
        except Exception as e:
            self.error = f"❌ Error: {str(e)}"
        
        self.cargando = False
        yield
    
    def limpiar(self):
        self.historial = []
        self.respuesta = ""
        self.fuentes = ""
        self.error = ""
    
    @rx.var
    def historial_texto(self) -> str:
        if not self.historial:
            return "No hay consultas en el historial."
        texto = ""
        for i, entry in enumerate(self.historial, 1):
            texto += f"📌 {i}\n"
            texto += f"   📅 {entry.get('timestamp', '')}\n"
            texto += f"   ❓ {entry.get('pregunta', '')[:50]}"
            if len(entry.get('pregunta', '')) > 50:
                texto += "..."
            texto += "\n"
            texto += f"   📚 {entry.get('fuentes', 'No hay fuentes')[:40]}"
            if len(entry.get('fuentes', '')) > 40:
                texto += "..."
            texto += "\n"
            texto += "-" * 30 + "\n"
        return texto