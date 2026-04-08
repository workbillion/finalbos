
import google.generativeai as genai
import json

genai.configure(api_key="ISI_GEMINI_KEY")
model = genai.GenerativeModel("gemini-pro")

def get_ai_decision(data):
    prompt = f'''
    You are a professional crypto futures trader.

    Price: {data['price']}
    Volume: {data['volume']}

    Decide:
    Bias: LONG / SHORT / NO TRADE
    Confidence: 0-100

    Return JSON only.
    '''

    try:
        res = model.generate_content(prompt)
        text = res.text

        if "LONG" in text:
            bias = "long"
        elif "SHORT" in text:
            bias = "short"
        else:
            bias = "none"

        return {
            "bias": bias,
            "confidence": 70
        }

    except Exception as e:
        print("AI ERROR:", e)
        return {"bias": "none", "confidence": 0}
