from flask import Flask, render_template_string
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

app = Flask(__name__)

# بيانات تاريخية تقريبية (1973 → 2024)
data = {
    "year":[1973,1980,1990,2000,2010,2020,2024],
    "temperature":[19.2,19.8,20.1,20.5,20.9,21.2,21.5],
    "humidity":[65,63,62,60,58,57,56],
    "pollution":[25,30,45,55,70,65,60],
    "phosphogypsum":[10,15,25,40,55,60,58]
}

df = pd.DataFrame(data)

@app.route("/")
def landing_page():
    # واجهة افتتاحية
    logo_url = "/static/logo.png"  # ضع الشعار هنا (يمكنك رفع الصورة في مجلد static)
    
    html = f"""
    <html>
    <head>
    <title>EcoSmart Gabès</title>
    <style>
    body {{
        margin:0;
        font-family:Arial;
        background:#0f172a;
        color:white;
    }}
    .hero {{
        height:100vh;
        display:flex;
        flex-direction:column;
        justify-content:center;
        align-items:center;
        text-align:center;
    }}
    .title {{
        font-size:60px;
        font-weight:bold;
        color:#22c55e;
    }}
    .subtitle {{
        font-size:22px;
        margin-top:10px;
        color:#cbd5f5;
    }}
    .button {{
        margin-top:40px;
        padding:15px 35px;
        font-size:18px;
        background:#22c55e;
        border:none;
        border-radius:10px;
        cursor:pointer;
        color:white;
    }}
    .button:hover {{
        background:#16a34a;
    }}
    .logo {{
        width:120px;
        margin-bottom:20px;
    }}
    </style>
    </head>
    <body>
    <div class="hero">
        <img class="logo" src="{logo_url}" alt="EcoSmart Gabès Logo">
        <h1 class="title">EcoSmart Gabès</h1>
        <p class="subtitle">AI Environmental Monitoring Platform</p>
        <p>Monitoring pollution, temperature, humidity, and phosphogypsum impact in Gabès using AI.</p>
        <a href="/dashboard"><button class="button">Open Dashboard</button></a>
    </div>
    </body>
    </html>
    """
    return render_template_string(html)

@app.route("/dashboard")
def dashboard():
    # مخطط الحرارة
    temp_fig = px.line(df, x="year", y="temperature", markers=True, title="Temperature Evolution in Gabès")
    hum_fig = px.line(df, x="year", y="humidity", markers=True, title="Humidity Evolution")

    # مؤشر التلوث والفوسفوجيبس
    pol_fig = go.Figure()
    pol_fig.add_trace(go.Bar(x=df["year"], y=df["pollution"], name="Pollution"))
    pol_fig.add_trace(go.Scatter(x=df["year"], y=df["phosphogypsum"], mode="lines+markers", name="Phosphogypsum"))
    pol_fig.update_layout(title="Pollution & Phosphogypsum Impact")

    # خريطة قابس
    map_fig = px.scatter_mapbox(lat=[33.88], lon=[10.10], zoom=7, height=400)
    map_fig.update_layout(mapbox_style="open-street-map", title="Environmental Map - Gabès")

    html = f"""
    <html>
    <head>
    <title>EcoSmart Gabès Dashboard</title>
    <style>
    body {{ margin:0; font-family:Arial; background:#0f172a; color:white; }}
    .header {{ text-align:center; padding:20px; font-size:40px; color:#22c55e; }}
    .grid {{ display:grid; grid-template-columns:1fr 1fr; gap:30px; padding:40px; }}
    .card {{ background:#1e293b; padding:20px; border-radius:15px; box-shadow:0 0 15px rgba(0,0,0,0.4); }}
    </style>
    </head>
    <body>
    <div class="header">🌍 EcoSmart Gabès Dashboard</div>
    <div class="grid">
        <div class="card"><h2>Temperature Evolution</h2>{temp_fig.to_html(full_html=False)}</div>
        <div class="card"><h2>Humidity Evolution</h2>{hum_fig.to_html(full_html=False)}</div>
        <div class="card"><h2>Pollution & Phosphogypsum</h2>{pol_fig.to_html(full_html=False)}</div>
        <div class="card"><h2>Environmental Map</h2>{map_fig.to_html(full_html=False)}</div>
    </div>
    </body>
    </html>
    """
    return render_template_string(html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=True)
