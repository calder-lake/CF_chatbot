from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd

app = FastAPI()

# Load your Excel or CSV file
df = pd.read_csv("CFTR2_30January2026.csv")

# Define what the incoming data looks like
class Query(BaseModel):
    variant_name: str

@app.post("/lookup")
def interpret_variant(data: Query):
    variant = data.variant_name.strip()
    
    # Your proven function
    for i in range(df.shape[0]):
        for j in range(4): 
            if str(df.iloc[i, j]).strip() == variant:
                # Return the result as a clean JSON package
                return {"status": "success", "result": df.iloc[i, 7]}
                
    return {"status": "not_found", "result": "Variant not found"}
