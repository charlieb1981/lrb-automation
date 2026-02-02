from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base
from datetime import datetime, timezone

Base = declarative_base()

def utc_now():
    return datetime.now(timezone.utc)

class Activity(Base):
    __tablename__ = 'activities'

    id = Column(Integer, primary_key=True)
    date = Column(DateTime, default=utc_now)
    project = Column(String, nullable=False)
    description = Column(String)
    hours = Column(Float)
    status = Column(String) # e.g., 'completed', 'in-progress'

    def __repr__(self):
        return f"<Activity(project='{self.project}', hours={self.hours}, status='{self.status}')>"

class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True)
    item = Column(String, nullable=False)
    supplier = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
    status = Column(String) # e.g., 'ordered', 'received', 'pending'
    project = Column(String)

    def __repr__(self):
        return f"<Order(item='{self.item}', supplier='{self.supplier}', status='{self.status}')>"

class Response(Base):
    __tablename__ = 'responses'

    id = Column(Integer, primary_key=True)
    client = Column(String, nullable=False)
    subject = Column(String)
    content = Column(String)
    created_at = Column(DateTime, default=utc_now)
    status = Column(String) # e.g., 'pending', 'sent'

    def __repr__(self):
        return f"<Response(client='{self.client}', subject='{self.subject}', status='{self.status}')>"
