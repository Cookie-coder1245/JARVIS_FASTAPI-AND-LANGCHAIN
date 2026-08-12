from fastapi import FastAPI,HTTPException,Depends,UploadFile,File
from pydantic import BaseModel,Field
from sqlalchemy.ext.asyncio import AsyncSession
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.messages import AIMessage,HumanMessage
from app.prompts import JARVIS_SYSTEM_PROMPT
from sqlalchemy import select
from contextlib import asynccontextmanager
from app.database import get_db,engine,Base
from app.model import Message
from app.llm import llm
from app.tools import tools
from app.agent import agent
from rag.upload import add_file_to_rag
import os 




class ChatRequest(BaseModel):
    session_id:str
    message:str=Field(min_length=1,max_length=5000)

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Runs when FastAPI starts
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    # Runs when FastAPI shuts down
    await engine.dispose()


app = FastAPI(lifespan=lifespan)


@app.get("/")
async def root():
    return {"name":"jarvis",
            "status":"online"}

@app.get("/health")
async def health():
    return {
        "status":"Healthy"
    }

@app.post("/chat")
async def chat(request:ChatRequest,db:AsyncSession=Depends(get_db)):

    result= await db.execute( select(Message).where(Message.session_id==request.session_id))
    db_messages=result.scalars().all()

    history_messages=[]

    for msg in db_messages:
        if msg.role == 'human':
            history_messages.append(HumanMessage(content=msg.content))

        if msg.role == 'ai':
            history_messages.append(AIMessage(content=msg.content))

        
   
    prompt=ChatPromptTemplate.from_messages([
        ('system',JARVIS_SYSTEM_PROMPT),
        MessagesPlaceholder("history"),
        ('human','{message}')
    ])
   

    messages=prompt.format_messages(
        history=history_messages,
        message=request.message
    )
    response=agent.invoke({"messages":messages})
    final_message=response["messages"][-1]

    ai_content = final_message.content

    if isinstance(ai_content, list):
        ai_content = "".join(
        item.get("text", "")
        for item in ai_content
        if isinstance(item, dict)
    )
    db.add(Message(session_id=request.session_id,
                         role="human",
                         content=request.message))

    db.add(Message(
    session_id=request.session_id,
    role="ai",
    content=ai_content
))

    await db.commit()

    return {
    "response": ai_content
}

@app.post("/rag/upload")
async def upload_rag_file(file: UploadFile = File(...)):

    upload_dir = "rag/uploads"

    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, file.filename)

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    result = add_file_to_rag(file_path)

    return result
    
   



