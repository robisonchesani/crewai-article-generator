import os
from dotenv import load_dotenv
import google.generativeai as genai

# Carregar .env
load_dotenv()

# Pegar chave
api_key = os.getenv("GOOGLE_API_KEY")

print("=" * 60)
print("TESTE DA API KEY - VERSÃO 2")
print("=" * 60)

if not api_key:
    print("❌ ERRO: GOOGLE_API_KEY não encontrada")
    exit()

print(f"✓ API Key encontrada: {api_key[:20]}...")

# Configurar
genai.configure(api_key=api_key)

print("\n📋 LISTANDO MODELOS DISPONÍVEIS:")
print("-" * 60)

try:
    # Listar modelos
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"✓ {model.name}")
    
    print("-" * 60)
    
    # Testar com gemini-pro (modelo estável)
    print("\n🧪 TESTANDO MODELO: gemini-pro")
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content("Diga apenas: OK")
    
    print(f"✓ Resposta: {response.text}")
    print("\n🎉 TUDO FUNCIONANDO PERFEITAMENTE!")
    print("=" * 60)
    
except Exception as e:
    print(f"\n❌ ERRO: {str(e)}")
    print("\nTente usar o modelo: gemini-pro")
    print("=" * 60)