# ContractorAssist

ContractorAssist is a specialized tool designed for owners of general contracting and electrical contracting companies. It helps manage daily activities, orders, and client responses, while automatically identifying flaws or missing information to ensure business profitability and customer satisfaction.

## Features

- **Activity Tracking**: Log daily site activities, hours, and project status.
- **Order Management**: Track material and service orders, suppliers, and pricing.
- **Response Monitoring**: Manage client communications and ensure timely responses.
- **Automated Validation**: Identify missing fields, late responses, or inconsistent data.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

To run the assistant, use the following command (ensuring you are in the project root):

```bash
python3 -m src.cli --help
```

You can also set the `DATABASE_URL` environment variable to use a different database:

```bash
DATABASE_URL=sqlite:///my_business.db python3 -m src.cli check-errors
```
