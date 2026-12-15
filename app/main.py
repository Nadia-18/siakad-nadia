   import os
   from fastapi import FastAPI

   app = FastAPI()
   REGION = os.getenv("REGION_NAME", "local")

   @app.get("/region")
   def region():
       return {"region": REGION}

   @app.get("/health")
   def health():
       return {"status": "ok", "region": REGION}
   

