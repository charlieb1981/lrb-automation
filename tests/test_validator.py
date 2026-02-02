from src.models import Activity, Order, Response
from src.validator import validate_activity, validate_order, validate_response
from datetime import datetime, timedelta, timezone

def test_validate_activity_missing_fields():
    activity = Activity(project="", description=None, hours=0)
    flaws = validate_activity(activity)
    assert "Missing project name." in flaws
    assert "Missing activity description." in flaws
    assert "Invalid hours: 0" in flaws

def test_validate_activity_valid():
    activity = Activity(project="New Project", description="Wiring", hours=4.5)
    flaws = validate_activity(activity)
    assert len(flaws) == 0

def test_validate_order_missing_fields():
    order = Order(item="", supplier=None, price=0, quantity=-1)
    flaws = validate_order(order)
    assert "Missing item name." in flaws
    assert "Missing supplier." in flaws
    assert "Invalid price: 0" in flaws
    assert "Invalid quantity: -1" in flaws

def test_validate_response_pending_too_long():
    # Over 24 hours ago
    old_date = datetime.now(timezone.utc) - timedelta(hours=25)
    response = Response(client="John Doe", status='pending', created_at=old_date)
    flaws = validate_response(response)
    assert "Response to John Doe has been pending for over 24 hours." in flaws

def test_validate_response_pending_recent():
    # 2 hours ago
    recent_date = datetime.now(timezone.utc) - timedelta(hours=2)
    response = Response(client="Jane Smith", status='pending', created_at=recent_date)
    flaws = validate_response(response)
    assert len(flaws) == 0

def test_validate_response_sent():
    # Sent response should not flag pending error even if old
    old_date = datetime.now(timezone.utc) - timedelta(hours=50)
    response = Response(client="John Doe", status='sent', created_at=old_date)
    flaws = validate_response(response)
    assert len(flaws) == 0
