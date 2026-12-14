<div align="center">

# Generador de exámenes PROXUS

**Cada pregunta lleva una cita literal. El código comprueba que está en el texto.**

Demo para PROXUS. Pegas apuntes y salen preguntas tipo test. `generator._verificar_cita` busca la cita como subcadena del texto fuente. La misma llamada mide tiempo y tokens y los compara entre GPT-4o-mini, Claude Haiku y Claude Sonnet.

[Probar la demo](https://proxus-marcos-demo.streamlit.app/) · [Cómo funciona](#cómo-funciona) · [Primeros pasos](#primeros-pasos) · [Comandos](#comandos) · [Avisar un fallo](https://github.com/MarcosCarbajoEchalecu/proxus-exam-generator/issues)

</div>

---

## Por qué

Un examen generado que cita una frase que no está en los apuntes no sirve en un aula. Pedirle al modelo que «no invente» no basta: la cita hay que comprobarla fuera del modelo.

Esta demo hace esa comprobación en código y, en la misma pantalla, enseña lo que costó la llamada y lo que costaría con otros dos modelos.

## Cómo funciona

```text
Apuntes → OpenRouter (salida estructurada) → cita_textual_literal → _verificar_cita → UI
```

1. **Entrada** — Streamlit (`app.py`) pide un texto de al menos 150 caracteres. Hay un ejemplo de fisiología muscular.
2. **Generación** — `generar_examen` llama a OpenRouter (`https://openrouter.ai/api/v1`) con el id del modelo elegido. Por defecto, 5 preguntas. El esquema Pydantic exige `cita_textual_literal` en cada una.
3. **Comprobación** — `_verificar_cita` normaliza espacios y exige que la cita (mínimo 10 caracteres) sea subcadena del texto. Si falla, la pregunta se muestra igual, marcada como no verificada.
4. **Telemetría** — latencia y tokens salen de `usage_metadata` de la respuesta. Si el proveedor no los manda, estima con tiktoken y lo marca. La comparativa aplica ese recuento a las tarifas de los tres modelos. No es una segunda llamada.

Tarifas en `pricing.py`, USD por 1M de tokens (entrada / salida):

- **GPT-4o-mini** — 0,150 / 0,600. Id OpenRouter: `openai/gpt-4o-mini`.
- **Claude 3.5 Haiku** — 0,80 / 4,00. Id: `anthropic/claude-3.5-haiku`.
- **Claude 3.5 Sonnet** — 3,00 / 15,00. Id: `anthropic/claude-3.5-sonnet`.

El tipo de cambio del código es 0,92 EUR por USD. La proyección por defecto de la interfaz es 50.000 exámenes.

## Funcionalidades

- **Cita obligatoria** en el esquema de cada pregunta.
- **Verificación por código**, no por el modelo. La pregunta no verificada se ve, no se oculta.
- **Tres modelos** elegibles en la barra lateral; todos pasan por OpenRouter.
- **Telemetría de la llamada real** — tiempo, tokens de entrada y de salida, y coste proyectado.
- **Clave de tres sitios** — campo de la UI, variable `OPENAI_API_KEY` o secret de Streamlit Cloud.

## Stack

- [**Streamlit**](https://streamlit.io/) - Interfaz (`streamlit==1.39.0`). `runtime.txt` fija Python 3.11.
- [**Pydantic**](https://docs.pydantic.dev/) - Esquema `PreguntaExamen` con la cita literal.
- [**LangChain**](https://www.langchain.com/) - Cliente `ChatOpenAI` apuntando a OpenRouter.
- [**OpenRouter**](https://openrouter.ai/) - Un endpoint para GPT-4o-mini, Claude 3.5 Haiku y Claude 3.5 Sonnet.
- [**tiktoken**](https://github.com/openai/tiktoken) - Estimación de tokens solo si falta la metadata.

## Primeros pasos

`SETUP_WINDOWS.md` crea el entorno con Python 3.13. `runtime.txt` declara 3.11 para Streamlit Cloud. Sirve cualquiera de las dos si las ruedas de `requirements.txt` instalan.

```bash
python -m venv venv
source venv/bin/activate          # Windows: .\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

# La clave de OpenRouter va en OPENAI_API_KEY.
# Local: copia .env.example a .env. Cloud: .streamlit/secrets.toml.example
streamlit run app.py
```

Abre [localhost:8501](http://localhost:8501). También puedes pegar la clave en la barra lateral; no se guarda en el repo. El despliegue en Streamlit Community Cloud está en `DESPLIEGUE.md` (archivo principal `app.py`, secret `OPENAI_API_KEY`).

## Comandos

| Command | Action |
| --- | --- |
| `python -m pip install -r requirements.txt` | Instala las dependencias fijadas |
| `streamlit run app.py` | Arranca la demo |
| `python -c "import streamlit, langchain_openai, pydantic, tiktoken"` | Comprueba el entorno, como en `SETUP_WINDOWS.md` |

## Estructura del proyecto

```text
proxus-exam-generator/
├── app.py                       # UI Streamlit y telemetría en pantalla
├── generator.py                 # Llamada a OpenRouter y _verificar_cita
├── schemas.py                   # PreguntaExamen y cita_textual_literal
├── pricing.py                   # Tarifas y proyección de coste
├── ejemplo_texto.py             # Apuntes de ejemplo
├── requirements.txt
├── runtime.txt                  # Python 3.11
├── .env.example                 # OPENAI_API_KEY
├── .github/
│   ├── workflows/despertar-demo.yml  # Visita la demo cada 6 h
│   └── scripts/despertar_demo.py    # La despierta si Streamlit la ha dormido
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml.example
├── SETUP_WINDOWS.md
├── VALIDACION_LOCAL.md
└── DESPLIEGUE.md
```

## Autor

**Marcos Carbajo Echalecu** · [LinkedIn](https://www.linkedin.com/in/marcos-carbajo) · [Portfolio](https://marcoscarbajoechalecu.github.io/Portfolio/)

- **GitHub:** [@MarcosCarbajoEchalecu](https://github.com/MarcosCarbajoEchalecu)

## Licencia

No se especifica licencia: el repositorio no tiene fichero `LICENSE`.
