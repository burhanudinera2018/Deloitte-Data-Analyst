"""
Script untuk mengecek model Ollama yang tersedia
"""
import subprocess
import requests

def check_ollama_models():
    """Check available Ollama models"""
    
    print("=" * 50)
    print("🔍 CHECKING OLLAMA MODELS")
    print("=" * 50)
    
    # Method 1: Using ollama command
    try:
        result = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
        if result.returncode == 0:
            print("\n📦 Models from 'ollama list':")
            print(result.stdout)
        else:
            print("\n❌ 'ollama list' command failed")
    except FileNotFoundError:
        print("\n❌ Ollama command not found")
    
    # Method 2: Using REST API
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code == 200:
            models = response.json().get('models', [])
            print("\n📦 Models from REST API:")
            for model in models:
                print(f"  - {model['name']} ({model['size']} bytes)")
        else:
            print(f"\n❌ REST API error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("\n❌ Cannot connect to Ollama REST API")
        print("   Make sure Ollama is running: 'ollama serve'")
    
    print("\n" + "=" * 50)
    print("✅ Recommended models for this project:")
    print("   - mistral:latest (best quality)")
    print("   - llama2:latest (good alternative)")
    print("=" * 50)

if __name__ == "__main__":
    check_ollama_models()