import click
from src.database import init_db
from src.actions import add_activity, add_order, add_response, get_activities, get_orders, get_responses
from src.validator import get_all_flaws

@click.group()
def cli():
    """ContractorAssist: Helping you manage your contracting business."""
    init_db()

@cli.command()
@click.option('--project', required=True, help='Project name')
@click.option('--description', help='Activity description')
@click.option('--hours', type=float, help='Hours spent')
@click.option('--status', default='completed', help='Activity status')
def log_activity(project, description, hours, status):
    """Log a daily activity."""
    add_activity(project, description, hours, status)
    click.echo(f"Activity logged for project {project}.")

@cli.command()
@click.option('--item', required=True, help='Item name')
@click.option('--supplier', help='Supplier name')
@click.option('--price', type=float, help='Price per unit')
@click.option('--quantity', type=int, help='Quantity ordered')
@click.option('--status', default='ordered', help='Order status')
@click.option('--project', help='Project name')
def log_order(item, supplier, price, quantity, status, project):
    """Log a material/service order."""
    add_order(item, supplier, price, quantity, status, project)
    click.echo(f"Order logged for {item} from {supplier}.")

@cli.command()
@click.option('--client', required=True, help='Client name')
@click.option('--subject', help='Subject of response')
@click.option('--content', help='Content of response')
@click.option('--status', default='pending', help='Response status')
def log_response(client, subject, content, status):
    """Log a client response."""
    add_response(client, subject, content, status)
    click.echo(f"Response logged for client {client}.")

@cli.command()
def check_errors():
    """Check for flaws or missing pieces in records."""
    flaws = get_all_flaws()

    found = False
    if flaws['activities']:
        click.echo("--- Activity Flaws ---")
        for a in flaws['activities']:
            click.echo(f"ID {a['id']} (Project: {a['project']}): {', '.join(a['flaws'])}")
        found = True

    if flaws['orders']:
        click.echo("\n--- Order Flaws ---")
        for o in flaws['orders']:
            click.echo(f"ID {o['id']} (Item: {o['item']}): {', '.join(o['flaws'])}")
        found = True

    if flaws['responses']:
        click.echo("\n--- Response Flaws ---")
        for r in flaws['responses']:
            click.echo(f"ID {r['id']} (Client: {r['client']}): {', '.join(r['flaws'])}")
        found = True

    if not found:
        click.echo("No flaws found! Great job.")

if __name__ == '__main__':
    cli()
