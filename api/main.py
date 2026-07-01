from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import database, schemas

app = FastAPI(title="Medical Warehouse API")

@app.get("/api/reports/visual-content", response_model=list[schemas.VisualStats])
def get_visual_stats(db: Session = Depends(database.get_db)):
    # Query your fct_image_detections table
    return db.execute("SELECT image_category, COUNT(*) as count FROM raw.fct_image_detections GROUP BY 1").fetchall()

@app.get("/api/search/messages")
def search_messages(query: str, limit: int = 10, db: Session = Depends(database.get_db)):
    sql = f"SELECT * FROM raw.fct_messages WHERE message_text LIKE '%{query}%' LIMIT {limit}"
    return db.execute(sql).fetchall()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Medical Warehouse API. Access documentation at /docs"}

@app.get("/api/reports/top-products")
def get_top_products(limit: int = 10, db: Session = Depends(database.get_db)):
    # Assuming you have a way to count product mentions (e.g., from messages)
    return db.execute(f"SELECT message_text, count(*) FROM raw.fct_messages GROUP BY 1 ORDER BY 2 DESC LIMIT {limit}").fetchall()

@app.get("/api/channels/{channel_name}/activity")
def get_channel_activity(channel_name: str, db: Session = Depends(database.get_db)):
    return db.execute(f"SELECT * FROM raw.fct_messages m JOIN raw.dim_channels c ON m.channel_key = c.channel_key WHERE c.channel_name = '{channel_name}'").fetchall()