from fastapi import FastAPI
import os
from dotenv import load_dotenv
import uvicorn

from models import Ticketcreate, Ticket
from services import AIservice

load_dotenv()

aiservice = AIservice()
tickets_db = []

app = FastAPI(title="AI App")


@app.get("/")
def home():
    return {"msg": "Support Agent API is running. Open /docs to try it."}


@app.get("/health")
def health():
    return {"msg": "Backend is Running"}


@app.post("/tickets")
def tickets(ticket: Ticketcreate):
    tickets_id = len(tickets_db) + 1

    prompt = f"""
    you are a support agent, given a problem by user you should answer it
    politely, clearly and concisely.

    user query:
    title: {ticket.title}
    description: {ticket.description}
    """

    response = aiservice.generate_reply(prompt)

    new_ticket = Ticket(
        title=ticket.title,
        description=ticket.description,
        id=tickets_id,
        ai_reply=response
    )

    tickets_db.append(new_ticket)

    return {
        "msg": "Ticket created successfully",
        "ticket": new_ticket
    }


@app.get("/tickets")
def get_tickets():
    return tickets_db


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True  # remove this in production 
    )
