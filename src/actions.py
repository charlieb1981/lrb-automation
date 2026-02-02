from src.models import Activity, Order, Response
from src.database import get_session

def add_activity(project, description, hours, status, date=None):
    session = get_session()
    activity = Activity(project=project, description=description, hours=hours, status=status)
    if date:
        activity.date = date
    session.add(activity)
    session.commit()
    session.refresh(activity)
    session.close()
    return activity

def add_order(item, supplier, price, quantity, status, project):
    session = get_session()
    order = Order(item=item, supplier=supplier, price=price, quantity=quantity, status=status, project=project)
    session.add(order)
    session.commit()
    session.refresh(order)
    session.close()
    return order

def add_response(client, subject, content, status='pending'):
    session = get_session()
    response = Response(client=client, subject=subject, content=content, status=status)
    session.add(response)
    session.commit()
    session.refresh(response)
    session.close()
    return response

def get_activities():
    session = get_session()
    activities = session.query(Activity).all()
    session.close()
    return activities

def get_orders():
    session = get_session()
    orders = session.query(Order).all()
    session.close()
    return orders

def get_responses():
    session = get_session()
    responses = session.query(Response).all()
    session.close()
    return responses
