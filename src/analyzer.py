"""
Data analysis module
"""
import pandas as pd
import numpy as np

class DaikiboAnalyzer:
    def __init__(self, df):
        self.df = df
    
    def downtime_by_factory(self):
        """Calculate total downtime per factory"""
        result = self.df.groupby('factory_display')['Unhealthy'].agg(['sum', 'count']).reset_index()
        result.columns = ['Factory', 'Downtime (minutes)', 'Total_Records']
        result['Downtime (minutes)'] = result['Downtime (minutes)'].astype(int)
        result = result.sort_values('Downtime (minutes)', ascending=False)
        return result
    
    def downtime_by_device(self, factory_name=None):
        """Calculate downtime per device type, optionally filtered by factory"""
        if factory_name:
            filtered_df = self.df[self.df['factory_display'] == factory_name]
        else:
            filtered_df = self.df
        
        result = filtered_df.groupby('deviceType')['Unhealthy'].sum().reset_index()
        result.columns = ['Device Type', 'Downtime (minutes)']
        result['Downtime (minutes)'] = result['Downtime (minutes)'].astype(int)
        result = result.sort_values('Downtime (minutes)', ascending=False)
        return result
    
    def downtime_trend(self, factory_name=None):
        """Analyze downtime trend over time"""
        if factory_name:
            filtered_df = self.df[self.df['factory_display'] == factory_name]
        else:
            filtered_df = self.df
        
        daily_downtime = filtered_df.groupby('date')['Unhealthy'].sum().reset_index()
        daily_downtime.columns = ['Date', 'Downtime (minutes)']
        return daily_downtime
    
    def get_worst_factory(self):
        """Get factory with highest downtime"""
        factory_stats = self.downtime_by_factory()
        return factory_stats.iloc[0]
    
    def get_worst_devices(self, factory_name, n=5):
        """Get top n worst devices in a factory"""
        device_stats = self.downtime_by_device(factory_name)
        return device_stats.head(n)
    
    def calculate_metrics(self):
        """Calculate key performance metrics"""
        metrics = {}
        
        # Overall stats
        metrics['total_downtime'] = self.df['Unhealthy'].sum()
        metrics['avg_daily_downtime'] = self.df.groupby('date')['Unhealthy'].sum().mean()
        
        # By factory
        factory_stats = self.downtime_by_factory()
        metrics['worst_factory'] = factory_stats.iloc[0]['Factory']
        metrics['worst_factory_downtime'] = factory_stats.iloc[0]['Downtime (minutes)']
        
        # By device
        device_stats = self.downtime_by_device()
        metrics['worst_device'] = device_stats.iloc[0]['Device Type']
        metrics['worst_device_downtime'] = device_stats.iloc[0]['Downtime (minutes)']
        
        return metrics