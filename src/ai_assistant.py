"""
AI Assistant module using Ollama REST API
"""
import streamlit as st
import requests
import json

class DaikiboAIAssistant:
    def __init__(self, model_name='mistral:latest', ollama_url='http://localhost:11434'):
        self.model_name = model_name
        self.ollama_url = ollama_url
        self.available_models = self.get_available_models()
        
    def get_available_models(self):
        """Get list of available models from Ollama"""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags")
            if response.status_code == 200:
                models = response.json().get('models', [])
                # Filter out embedding models
                return [m['name'] for m in models if 'embed' not in m['name'].lower()]
            return []
        except:
            return ['mistral:latest', 'llama2:latest']  # Fallback
    
    def check_ollama(self):
        """Check if Ollama is available and has models"""
        try:
            # Check connection
            response = requests.get(f"{self.ollama_url}/api/tags")
            if response.status_code != 200:
                st.warning("⚠️ Ollama tidak merespons dengan benar.")
                return False
            
            # Check if any models available
            models = self.get_available_models()
            if not models:
                st.warning("⚠️ Tidak ada model chat terdownload di Ollama.")
                st.info("Jalankan: `ollama pull mistral` atau `ollama pull llama2` di terminal")
                return False
            
            # Check if requested model exists
            if self.model_name not in models:
                st.warning(f"⚠️ Model '{self.model_name}' tidak ditemukan.")
                st.info(f"Model tersedia: {', '.join(models[:3])}")
                # Auto-select first available model
                self.model_name = models[0]
                st.info(f"✓ Menggunakan model: {self.model_name}")
            
            return True
            
        except requests.exceptions.ConnectionError:
            st.warning("⚠️ Ollama tidak terdeteksi. Pastikan Ollama sudah running.")
            st.info("Jalankan: `ollama serve` di terminal terpisah")
            return False
    
    def generate_insights(self, factory_df, device_df, selected_factory=None):
        """Generate insights using local LLM via REST API"""
        
        if not self.check_ollama():
            return "⚠️ AI Assistant tidak tersedia. Silakan setup Ollama terlebih dahulu."
        
        # Prepare data summary
        top_factory = factory_df.iloc[0]
        
        if selected_factory:
            # Filter device data for selected factory
            if 'Factory' in device_df.columns:
                device_data = device_df[device_df['Factory'] == selected_factory]
            else:
                device_data = device_df
            
            prompt = f"""You are a data analyst at Daikibo manufacturing company. Analyze this telemetry data and provide insights in Indonesian language.

CONTEXT:
- 4 factories: Tokyo (Japan), Osaka (Japan), Berlin (Germany), Shenzhen (China)
- 9 machine types per factory
- Data every 10 minutes for May 2021

STATISTICS:
Overall worst factory: {top_factory['Factory']}
Total downtime: {top_factory['Downtime (minutes)']:.0f} minutes

For factory {selected_factory}, top 5 machines by downtime:
{device_data.head(5).to_string(index=False)}

INSTRUCTIONS:
Provide a brief analysis (3-4 sentences) in Indonesian covering:
1. Severity of problems at {selected_factory}
2. Identify top 2 problematic machines and possible causes
3. Concrete recommendations to reduce downtime

Keep it concise and professional."""
        else:
            prompt = f"""You are a data analyst at Daikibo manufacturing company. Analyze this telemetry data and provide insights in Indonesian language.

STATISTICS:
Downtime per factory:
{factory_df.to_string(index=False)}

Top 5 machines by downtime (all factories):
{device_df.head(5).to_string(index=False)}

Total downtime: {factory_df['Downtime (minutes)'].sum():.0f} minutes
Daily average: {factory_df['Downtime (minutes)'].sum()/30:.0f} minutes

INSTRUCTIONS:
Provide a brief analysis (3-4 sentences) in Indonesian covering:
1. Which factory is most problematic and how severe
2. Which machine types are most problematic overall
3. General maintenance strategy recommendations

Keep it concise and professional."""
        
        try:
            response = requests.post(
                f"{self.ollama_url}/api/chat",
                json={
                    "model": self.model_name,
                    "messages": [{"role": "user", "content": prompt}],
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "num_predict": 500
                    }
                },
                timeout=60  # Increased timeout for larger models
            )
            
            if response.status_code == 200:
                result = response.json()
                return result['message']['content']
            else:
                return f"Error {response.status_code}: {response.text}"
                
        except requests.exceptions.Timeout:
            return "⏱️ Waktu permintaan habis. Model mungkin perlu waktu lebih lama."
        except Exception as e:
            return f"Error: {str(e)}"