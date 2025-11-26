import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()
# NOTION_DATABASE_ID = os.environ.get("NOTION_DATABASE_ID") # Parent page ID where DBs will be created

def create_database(headers, parent_page_id, title, properties):
    url = "https://api.notion.com/v1/databases"
    data = {
        "parent": {"type": "page_id", "page_id": parent_page_id},
        "title": [{"type": "text", "text": {"content": title}}],
        "properties": properties
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        print(f"Successfully created database: {title}")
        return response.json()
    else:
        print(f"Failed to create database: {title}")
        print(response.text)
        return None

def main():
    notion_key = os.environ.get("NOTION_KEY")
    parent_page_id = os.environ.get("NOTION_PAGE_ID") # Using PAGE_ID as parent for DBs

    if not notion_key or not parent_page_id:
        print("Error: NOTION_KEY and NOTION_PAGE_ID environment variables must be set.")
        return

    headers = {
        "Authorization": f"Bearer {notion_key}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }

    # Orders DB
    orders_properties = {
        "Client Name": {"title": {}},
        "Due Date": {"date": {}},
        "Status": {
            "select": {
                "options": [
                    {"name": "Inquiry", "color": "gray"},
                    {"name": "Quoting", "color": "yellow"},
                    {"name": "Confirmed", "color": "blue"},
                    {"name": "In Progress", "color": "orange"},
                    {"name": "Completed", "color": "green"}
                ]
            }
        },
        "Total Price": {"number": {"format": "dollar"}},
        "Ref Images": {"files": {}}
    }
    orders_db = create_database(headers, parent_page_id, "Orders", orders_properties)
    if orders_db:
        create_test_order(headers, orders_db["id"])

    # Inventory DB
    inventory_properties = {
        "Item Name": {"title": {}},
        "Quantity": {"number": {}},
        "Unit": {"select": {"options": [{"name": "kg"}, {"name": "g"}, {"name": "L"}, {"name": "ml"}, {"name": "units"}]}},
        "Reorder Threshold": {"number": {}}
    }
    create_database(headers, parent_page_id, "Inventory", inventory_properties)

    # Recipes DB
    recipes_properties = {
        "Flavor Name": {"title": {}},
        "Yields": {"number": {}},
        "Ingredients": {"rich_text": {}} # Simplified for now, could be relation
    }
    create_database(headers, parent_page_id, "Recipes", recipes_properties)

def create_test_order(headers, database_id):
    url = "https://api.notion.com/v1/pages"
    data = {
        "parent": {"database_id": database_id},
        "properties": {
            "Client Name": {"title": [{"text": {"content": "Test Client"}}]},
            "Status": {"select": {"name": "Inquiry"}},
            "Total Price": {"number": 100.00}
        }
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        print("Successfully created test order.")
    else:
        print("Failed to create test order.")
        print(response.text)

if __name__ == "__main__":
    main()
