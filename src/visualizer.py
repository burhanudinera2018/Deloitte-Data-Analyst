"""
Visualization module using Plotly
"""
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

class DaikiboVisualizer:
    def __init__(self):
        self.color_scheme = {
            'factory': 'Reds',
            'device': 'Blues',
            'trend': 'Greens'
        }
    
    def create_factory_chart(self, factory_df, title="Waktu Henti per Pabrik"):
        """Create bar chart for factory downtime"""
        fig = px.bar(
            factory_df,
            x='Factory',
            y='Downtime (minutes)',
            title=title,
            color='Downtime (minutes)',
            color_continuous_scale=self.color_scheme['factory'],
            text='Downtime (minutes)',
            hover_data=['Total_Records']
        )
        
        fig.update_layout(
            xaxis_title='Pabrik',
            yaxis_title='Total Waktu Henti (menit)',
            xaxis_tickangle=-45,
            height=500,
            showlegend=False,
            title_x=0.5,
            title_font_size=16
        )
        
        fig.update_traces(
            texttemplate='%{text:.0f}',
            textposition='outside',
            marker_line_color='black',
            marker_line_width=1,
            hovertemplate='<b>%{x}</b><br>' +
                         'Waktu Henti: %{y:,.0f} menit<br>' +
                         'Total Records: %{customdata[0]:,}<br>' +
                         '<extra></extra>'
        )
        
        return fig
    
    def create_device_chart(self, device_df, title="Waktu Henti per Jenis Perangkat"):
        """Create bar chart for device downtime"""
        fig = px.bar(
            device_df,
            x='Device Type',
            y='Downtime (minutes)',
            title=title,
            color='Downtime (minutes)',
            color_continuous_scale=self.color_scheme['device'],
            text='Downtime (minutes)'
        )
        
        fig.update_layout(
            xaxis_title='Jenis Perangkat',
            yaxis_title='Total Waktu Henti (menit)',
            xaxis_tickangle=-45,
            height=500,
            showlegend=False,
            title_x=0.5,
            title_font_size=16
        )
        
        fig.update_traces(
            texttemplate='%{text:.0f}',
            textposition='outside',
            marker_line_color='black',
            marker_line_width=1,
            hovertemplate='<b>%{x}</b><br>' +
                         'Waktu Henti: %{y:,.0f} menit<br>' +
                         '<extra></extra>'
        )
        
        return fig
    
    def create_trend_chart(self, trend_df, title="Tren Waktu Henti Harian"):
        """Create line chart for downtime trend"""
        fig = px.line(
            trend_df,
            x='Date',
            y='Downtime (minutes)',
            title=title,
            markers=True
        )
        
        fig.update_layout(
            xaxis_title='Tanggal',
            yaxis_title='Waktu Henti (menit)',
            height=400,
            title_x=0.5
        )
        
        fig.update_traces(
            line_color='crimson',
            marker_color='crimson',
            hovertemplate='<b>%{x}</b><br>' +
                         'Waktu Henti: %{y:,.0f} menit<br>' +
                         '<extra></extra>'
        )
        
        return fig
    
    def create_dashboard_layout(self, factory_fig, device_fig, metrics):
        """Create combined dashboard layout (not used in Streamlit directly)"""
        # This is for reference, Streamlit handles layout better
        pass