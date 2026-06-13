from openai import OpenAI


def generate_response(promt, api_key, model = "llama-3.1-8b-instant", temperature = 0.2, max_token = 500):
    if not api_key:
        return "API key required"
    
    client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role":"user","content":f"{promt}"}],
            temperature=temperature,
            max_tokens=max_token,
        )
        return response.choices[0].message.content
    
    except Exception as e:
        print(f"Failed to get respnse from model: {model} | error : {e}")
