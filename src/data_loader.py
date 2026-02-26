"""
Data loading and preprocessing module
"""
import json
import pandas as pd
from datetime import datetime
import streamlit as st

@st.cache_data
def load_telemetry_data(file_path='data/daikibo-telemetry-data.json'):
    """Load JSON telemetry data and prepare for analysis"""
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
        
        # Convert to DataFrame
        df = pd.json_normalize(data)
        
        # Extract location information
        df['country'] = df['location.country']
        df['city'] = df['location.city']
        df['factory'] = df['location.factory']
        
        # Create factory display name mapping
        factory_names = {
            'daikibo-factory-meiyo': 'Daikibo Meiyo (Tokyo, Jepang)',
            'daikibo-factory-seiko': 'Daikibo Seiko (Osaka, Jepang)',
            'daikibo-factory-berlin': 'Daikibo Berlin (Berlin, Jerman)',
            'daikibo-factory-shenzhen': 'Daikibo Shenzhen (Shenzhen, Cina)'
        }
        df['factory_display'] = df['factory'].map(factory_names)
        
        # Convert timestamp
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        df['date'] = df['timestamp'].dt.date
        df['hour'] = df['timestamp'].dt.hour
        
        return df
    
    except FileNotFoundError:
        st.error(f"File tidak ditemukan: {file_path}")
        st.stop()
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        st.stop()

def add_unhealthy_column(df):
    """Add 'Unhealthy' column with value 10 for unhealthy status"""
    # Define unhealthy status indicators
    unhealthy_indicators = ['unhealthy', 'error', 'fault', 'down', 'maintenance', 'broken']
    
    # Create unhealthy column (10 for unhealthy, 0 for healthy)
    df['Unhealthy'] = df['data.status'].apply(
        lambda x: 10 if str(x).lower() in unhealthy_indicators else 0
    )
    
    return df

def get_data_summary(df):
    """Get basic statistics about the dataset"""
    summary = {
        'total_records': len(df),
        'unique_devices': df['deviceID'].nunique(),
        'device_types': df['deviceType'].nunique(),
        'factories': df['factory_display'].nunique(),
        'date_range': f"{df['date'].min()} to {df['date'].max()}",
        'total_downtime': df['Unhealthy'].sum(),
        'unhealthy_records': df[df['Unhealthy'] > 0].shape[0]
    }
    return summary