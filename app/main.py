from fastapi import FastAPI
from pydantic import BaseModel,Field
from app.agent.assistant import HardwareAssistant
api=FastAPI(title='Local Hardware Q&A Assistant')
assistant=HardwareAssistant()
class Ask(BaseModel): question:str=Field(min_length=2,max_length=1000)
@api.get('/health')
def health(): return {'status':'ok','mode':'local-first'}
@api.post('/ask')
def ask(payload:Ask): return assistant.ask(payload.question)
