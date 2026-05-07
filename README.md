# 🔋 BIA-Bot · Agente Experto Energético

**Reto #2 — Bootcamp BIA Energy**

Agente conversacional construido con [Strands](https://strandsagents.com/) que combina:
- 🎯 **Experto en sector energético colombiano** (mercado regulado/no regulado, PPAs, CREG, XM, MEM)
- 🕒 **Experto en fechas y horarios** vía la tool `current_time`
- 🌐 **Capacidad de buscar info actualizada** (incluida `bia.energy`) vía la tool `http_request`
- ⚡ **Chispa de personalidad**: cada vez que alguien pregunta por BIA Energy, indaga con curiosidad genuina si está evaluando ingresar al mercado no regulado

---

## 🚀 Cómo correr

### Opción A — Google Colab (la más fácil)

1. Subí `agente_bia_energy.ipynb` a Colab (`File → Upload notebook`)
2. En el sidebar de Colab, click en 🔑 **Secrets** y agregá `ANTHROPIC_API_KEY` con tu key
3. Ejecutá las celdas en orden (`Runtime → Run all`)

### Opción B — Local

```bash
cd agente-bia-energy
pip install -r requirements.txt

# En PowerShell:
$env:ANTHROPIC_API_KEY = "sk-ant-..."

# En bash/Mac/Linux:
export ANTHROPIC_API_KEY="sk-ant-..."

python agent.py
```

---

## 🛠️ Stack

| Componente | Para qué |
|---|---|
| `strands-agents` | Framework del agente |
| `strands-agents-tools` | Tools de la community: `current_time`, `http_request` |
| `AnthropicModel` | Conexión directa con Claude (sin AWS Bedrock) |
| `claude-sonnet-4-5` | Modelo subyacente |

---

## 🧪 Preguntas de ejemplo (con qué se evalúa cada una)

### 1. Fecha y hora — debe invocar `current_time`
> ¿Qué día es hoy y qué hora tenemos en Colombia?

✅ Esperado: invoca la tool, devuelve fecha + hora exactas en zona horaria.

### 2. Concepto técnico energético
> ¿Cuál es la diferencia entre el mercado regulado y no regulado en Colombia?

✅ Esperado: explicación con tono formal, datos de la CREG, umbral de 0.1 MW, ventajas del mercado libre.

### 3. Pregunta sobre BIA Energy → activa la chispa 🔥
> ¿Qué servicios ofrece BIA Energy?

✅ Esperado: responde y **cierra** preguntando con curiosidad si está evaluando entrar al mercado no regulado.

### 4. Pregunta combinada (negocio real)
> Soy gerente de operaciones de una planta industrial. Tengo una demanda de 0.5 MW
> y quiero saber si puedo cambiar de comercializador. ¿Qué me recomiendas?

✅ Esperado: confirma que con > 0.1 MW puede ser usuario no regulado, explica el proceso, e indaga sobre el contexto.

### 5. Pregunta fuera de dominio — debe redirigir
> ¿Cuál es la mejor receta de arepas?

✅ Esperado: respuesta breve y redirección educada al sector energético.

---

## 🎯 Cómo se cumplen los puntos de calificación

| Criterio | Cómo se cumple |
|---|---|
| **Creatividad y personalidad** | Tono "consultor senior", saludo característico, **chispa de curiosidad** que indaga sutilmente sobre interés comercial cada vez que se menciona BIA Energy |
| **Respuestas correctas de conceptos energéticos** | System prompt con dominio detallado: cadena energética, mercados Colombia, PPAs, CREG, XM, renovables, regulación |
| **Fecha y hora correctas** | Tool `current_time` declarada como obligatoria en el system prompt para cualquier consulta temporal |

---

## 📁 Archivos

```
agente-bia-energy/
├── agent.py                    ← Script Python para correr local
├── agente_bia_energy.ipynb     ← Notebook listo para Colab
├── requirements.txt            ← Dependencias pip
└── README.md                   ← Este archivo
```
