from fastapi import FastAPI, Request, HTTPException, Path
from fastapi.middleware.cors import CORSMiddleware
import requests
import uvicorn

app = FastAPI(title="Oracle Proxy")

ORACLE_BASE_URL = "https://gp8wf9ag.adb.me-jeddah-1.oraclecloud.com/ords/petrolube_staging/"

# Allow all CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ALLOWED_TABLES = {
    "table1_11",
    "petromin_ar_transaction_report",
    "petromin_outstanding_order_details_report",
    "raw_materials",
    "customer_table",
    "upload_records_pricing",
    "bag_pricing",
    "dfa_bag_pricing",
    "hd_dfa_bag_pricing",
    "sales",
    "price_simulation",
    "plants_energy_system",
    "equipment_energy_system",
    "dailyreadings_energy_system",
    "alerts_energy_system",
    "ai_plan_steps_energy_system",
    "annualsummary_energy_system",
    "role_lookup",
    "priority_lookup_audit",
    "overall_risk_rating_lookup_audit",
    "audit_status_lookup",
    "escalation_level_lookup_audit",
    "user_audit",
    "user_role_audit",
    "region",
    "department_audit",
    "department_contact_audit",
    "audit_master",
    "audit_lor",
    "finding_audit",
    "file_audit",
    "sof",
    "draft_report",
    "draft_report_version",
    "final_report_audit",
    "master_database_observation_audit",
    "reminder_escalation_audit",
    "audit_event_audit",
    "daily_readings",
    "alerts",
    "ai_plan_steps",
    "complaints_complaints_system",
    "focal_complaints_system",
    "attachments_complaints_system"
}

@app.get("/")
def root():
    return {"status": "Proxy running", "usage": "/oracle/{table_name}"}

@app.get("/oracle/{table}")
def read_data(table: str, request: Request = None):
    if table not in ALLOWED_TABLES:
        raise HTTPException(status_code=403, detail=f"Table '{table}' not allowed")
    
    query_string = request.url.query
    full_url = f"{ORACLE_BASE_URL}{table}/"
    if query_string:
        full_url += f"?{query_string}"
    
    try:
        response = requests.get(full_url, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/oracle/{table}")
async def create_data(table: str, req: Request):
    if table not in ALLOWED_TABLES:
        raise HTTPException(status_code=403, detail=f"Table '{table}' not allowed")
    
    url = f"{ORACLE_BASE_URL}{table}/"
    try:
        body = await req.json()
        response = requests.post(url, json=body, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/oracle/{table}")
async def update_data(table: str, req: Request):
    if table not in ALLOWED_TABLES:
        raise HTTPException(status_code=403, detail=f"Table '{table}' not allowed")
    
    url = f"{ORACLE_BASE_URL}{table}/"
    try:
        body = await req.json()
        response = requests.put(url, json=body, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/oracle/{table}")
async def delete_data(table: str, req: Request):
    if table not in ALLOWED_TABLES:
        raise HTTPException(status_code=403, detail=f"Table '{table}' not allowed")
    
    url = f"{ORACLE_BASE_URL}{table}/"
    try:
        body = await req.json()
        response = requests.delete(url, json=body, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)