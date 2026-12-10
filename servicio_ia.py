import os
from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):
    """Consulta a la API de Gemini para obtener una accion correctiva en campo."""
    clave_api = os.environ.get("GEMINI_API_KEY")

    if not clave_api:
        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."

    try:
        cliente_ia = genai.Client(api_key=clave_api)

        prompt = f"""
Eres un ingeniero agrónomo especialista en postcosecha y cadena de frío de arándanos en Lambayeque, Perú.
Analiza la siguiente lectura de cámara frigorífica y redacta una instrucción técnica breve (máximo 3 líneas) dirigida al operario de planta.

REGLAS ESTRICTAS DE NUESTRA PLANTA (NO LAS CONTRADIGAS):
- Rango ÓPTIMO del arándano en cámara: entre 4.0 °C y 6.0 °C.
- Menor a 4.0 °C: ALERTA: RIESGO DE CONGELAMIENTO (protocolo preventivo interno, aunque el punto de congelación físico sea menor).
- Mayor a 6.0 °C: ALERTA: RIESGO DE DESCOMPOSICION.
- Nunca digas que una alerta del sistema es falsa o errónea; respalda siempre el estado detectado.

DATOS DE LA LECTURA:
- Lote: {lote}
- Temperatura: {temperatura} °C
- Humedad: {humedad} %
- Estado Detectado por el sistema: {estado_alerta}

Indica la acción inmediata que debe tomar el operario.
"""

        respuesta = cliente_ia.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return respuesta.text.strip()

    except Exception as error:
        return f"No se pudo conectar con el servicio de IA: {str(error)}"