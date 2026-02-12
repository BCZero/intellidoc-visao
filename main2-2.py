from fastapi import FastAPI, UploadFile, File
from openai import OpenAI
import base64

app = FastAPI(title="IntelliDoc - Visão")
# Usando o cliente padrão para garantir compatibilidade
client = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')

@app.post("/descrever_evidencia")
async def ver_imagem(
    arquivo: UploadFile = File(...),
    foco: str = "Descreva a imagem para um laudo policial."
):
    print(f"\n--- [DEBUG] INÍCIO: {arquivo.filename} ---")
    
    conteudo = await arquivo.read()
    img_b64 = base64.b64encode(conteudo).decode('utf-8')
    
    print(f"--- [DEBUG] ENVIANDO PARA OLLAMA (MOONDREAM)...")
    
    try:
        response = client.chat.completions.create(
            model="moondream",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": foco},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}
                        }
                    ]
                }
            ]
        )
        
        resultado = response.choices[0].message.content
        print(f"--- [DEBUG] RESPOSTA DA IA: {resultado}")
        print(f"--- [DEBUG] FIM ---\n")
        
        return {"laudo_visual": resultado}

    except Exception as e:
        print(f"--- [DEBUG] ERRO: {str(e)}")
        return {"error": str(e)}