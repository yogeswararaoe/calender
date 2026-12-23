from fastapi import FastAPI
from datetime import date

app = FastAPI()

# Temporary Calendar Database
events = {
    1: {
        "title": "Team Meeting",
        "description": "Project discussion",
        "event_date": "2026-12-24",
        "event_time": "10:00 AM",
        "location": "Office"
    },
    2: {
        "title": "Python Class",
        "description": "Python learning session",
        "event_date": "2026-12-25",
        "event_time": "02:00 PM",
        "location": "Online"
    },
    3: {
        "title": "Project Review",
        "description": "Calendar project review",
        "event_date": "2026-12-26",
        "event_time": "11:00 AM",
        "location": "Office"
    }
}


# GET - View all events
@app.get("/events")
def get_events():
    return events


# GET - View one event
@app.get("/events/{event_id}")
def get_event(event_id: int):
    if event_id in events:
        return events[event_id]

    return {"message": "Event not found"}


# POST - Add a new event
@app.post("/events/{event_id}")
def add_event(
    event_id: int,
    title: str,
    description: str,
    event_date: str,
    event_time: str,
    location: str
):
    if event_id in events:
        return {"message": "Event already exists"}

    events[event_id] = {
        "title": title,
        "description": description,
        "event_date": event_date,
        "event_time": event_time,
        "location": location
    }

    return {"message": "Event added successfully"}


# PUT - Update event details
@app.put("/events/{event_id}")
def update_event(
    event_id: int,
    title: str,
    description: str,
    event_date: str,
    event_time: str,
    location: str
):
    if event_id not in events:
        return {"message": "Event not found"}

    events[event_id] = {
        "title": title,
        "description": description,
        "event_date": event_date,
        "event_time": event_time,
        "location": location
    }

    return {"message": "Event updated successfully"}


# DELETE - Remove an event
@app.delete("/events/{event_id}")
def delete_event(event_id: int):
    if event_id not in events:
        return {"message": "Event not found"}

    del events[event_id]

    return {"message": "Event deleted successfully"}