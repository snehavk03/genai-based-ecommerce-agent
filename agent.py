import os, time, json
from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted

# --- Load environment and configure Gemini ---
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL_NAME = "models/gemini-2.5-flash"
model = genai.GenerativeModel(model_name=MODEL_NAME)

def ask_gemini(query, schema, data_sample=None):
    """
    Send user query + small dataset sample to Gemini and get structured JSON output.
    """

    # Convert small data sample to text
    data_text = ""
    if data_sample:
        try:
            data_text = json.dumps(data_sample[:100])  # keep only 100 rows max
        except Exception:
            data_text = str(data_sample)[:8000]

    prompt = f"""
    You are a data analysis assistant.
    You are given:
    - Dataset schema: {schema}
    - A small sample of the data (in JSON): {data_text[:8000]}
    - A user question: "{query}"

    Use the data sample to estimate or compute actual values whenever possible
    (e.g. averages, totals, counts, percentages). 
    Give numeric answers where possible instead of describing the method.

    Respond strictly in JSON format like this:
    {{
      "insight": "clear numeric or factual answer",
      "suggested_plot": "bar" | "line" | "pie" | "none",
      "columns_to_plot": ["col1", "col2"]
    }}
    Output only valid JSON — no markdown, text, or code fences.
    """

    for attempt in range(3):
        try:
            response = model.generate_content(prompt)
            text = response.text.strip()
            text = text.replace("```json", "").replace("```", "").strip()

            try:
                return json.loads(text)
            except json.JSONDecodeError:
                # Fallback: Gemini returned plain text
                return {
                    "insight": text,
                    "suggested_plot": "none",
                    "columns_to_plot": []
                }

        except ResourceExhausted:
            print("⚠️ Rate limit hit. Retrying in 30s...")
            time.sleep(30)

    return {
        "insight": "Rate limit exceeded or no valid response.",
        "suggested_plot": "none",
        "columns_to_plot": []
    }
