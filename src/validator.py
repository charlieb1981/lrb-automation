from datetime import datetime, timedelta, timezone
from src.models import Activity, Order, Response
from src.database import get_session

def validate_activity(activity):
    flaws = []
    if not activity.project or activity.project.strip() == "":
        flaws.append("Missing project name.")
    if not activity.description or activity.description.strip() == "":
        flaws.append("Missing activity description.")
    if activity.hours is None or activity.hours <= 0:
        flaws.append(f"Invalid hours: {activity.hours}")
    return flaws

def validate_order(order):
    flaws = []
    if not order.item or order.item.strip() == "":
        flaws.append("Missing item name.")
    if not order.supplier or order.supplier.strip() == "":
        flaws.append("Missing supplier.")
    if order.price is None or order.price <= 0:
        flaws.append(f"Invalid price: {order.price}")
    if order.quantity is None or order.quantity <= 0:
        flaws.append(f"Invalid quantity: {order.quantity}")
    return flaws

def validate_response(response):
    flaws = []
    if not response.client or response.client.strip() == "":
        flaws.append("Missing client name.")

    if response.status == 'pending':
        # Ensure response.created_at is timezone-aware if it's stored without it,
        # or compare carefully. SQLAlchemy DateTime usually returns naive UTC.
        now = datetime.now(timezone.utc)
        created_at = response.created_at
        if created_at.tzinfo is None:
            created_at = created_at.replace(tzinfo=timezone.utc)

        if now - created_at > timedelta(hours=24):
            flaws.append(f"Response to {response.client} has been pending for over 24 hours.")

    return flaws

def get_all_flaws():
    session = get_session()
    all_flaws = {
        'activities': [],
        'orders': [],
        'responses': []
    }

    activities = session.query(Activity).all()
    for a in activities:
        flaws = validate_activity(a)
        if flaws:
            all_flaws['activities'].append({'id': a.id, 'project': a.project, 'flaws': flaws})

    orders = session.query(Order).all()
    for o in orders:
        flaws = validate_order(o)
        if flaws:
            all_flaws['orders'].append({'id': o.id, 'item': o.item, 'flaws': flaws})

    responses = session.query(Response).all()
    for r in responses:
        flaws = validate_response(r)
        if flaws:
            all_flaws['responses'].append({'id': r.id, 'client': r.client, 'flaws': flaws})

    session.close()
    return all_flaws
