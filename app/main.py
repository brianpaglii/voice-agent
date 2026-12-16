from fastapi import FastAPI

app = FastAPI(
    title="Voice Agent",
    description="An AI-powered voice agent that can perform payment reminder conversations with Filipino Customers using Tagalog, English, and Taglish.",
    summary="Voice agent for payment reminder (Tagalog, English and Taglish)",
    version="0.1.0",
    contact={
        "name" : "Brian Paglinawan",
        "email" : "brian.paglinawan.2002@gmail.com",
    },
    license_info={
        "name" : "MIT License",
        "url" : "https://mit-license.org/"
    }

)

@app.get("/")
async def root():
    return {"message" : "Hello World"}
