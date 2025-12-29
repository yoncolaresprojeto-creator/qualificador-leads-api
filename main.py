from fastapi import FastAPI, BackgroundTasks
   from fastapi.middleware.cors import CORSMiddleware
   from pydantic import BaseModel
   import time
   import random
   
   app = FastAPI()
   
   # Permitir requisições do Lovable
   app.add_middleware(
       CORSMiddleware,
       allow_origins=["*"],
       allow_methods=["*"],
       allow_headers=["*"],
   )
   
   class ExtrairRequest(BaseModel):
       perfil_alvo: str
       user_id: str = "anonymous"
   
   # Status das extrações
   jobs = {}
   
   @app.get("/")
   def root():
       return {"status": "API Online", "version": "1.0"}
   
   @app.post("/extrair")
   async def extrair_seguidores(request: ExtrairRequest, background_tasks: BackgroundTasks):
       job_id = f"{request.perfil_alvo}_{int(time.time())}"
       jobs[job_id] = {"status": "processando", "progresso": 0}
       
       # Simular extração (você vai substituir pelo código Selenium real)
       background_tasks.add_task(processar_extracao, job_id, request.perfil_alvo)
       
       return {"job_id": job_id, "message": "Extração iniciada"}
   
   @app.get("/status/{job_id}")
   def verificar_status(job_id: str):
       return jobs.get(job_id, {"status": "não encontrado"})
   
   def processar_extracao(job_id: str, perfil: str):
       # AQUI VAI SEU CÓDIGO SELENIUM
       # Por enquanto, simulação:
       for i in range(0, 101, 10):
           jobs[job_id]["progresso"] = i
           time.sleep(1)
       
       jobs[job_id]["status"] = "concluído"
       jobs[job_id]["total"] = random.randint(100, 500)
```

   **Arquivo 2: `requirements.txt`**
```
   fastapi==0.104.1
   uvicorn[standard]==0.24.0
   pydantic==2.5.0
   selenium==4.15.0
   webdriver-manager==4.0.1
