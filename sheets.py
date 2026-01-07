import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

def connect_sheet():
    scope = ["https://spreadsheets.google.com/feeds",
             "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "service_account.json", scope
    )
    client = gspread.authorize(creds)
    #sheet = client.open("Server_Load_Data").sheet1
    sheet = client.open_by_key("1rSE3CPlxBfNXLBJe0z9JwJ2-cxavORPtfCX3ofqq-9g").sheet1

    return sheet

def log_request(username, server):
    sheet = connect_sheet()
    sheet.append_row([
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        username,
        server
    ])

def get_stats():
    sheet = connect_sheet()
    data = sheet.get_all_records()

    stats = {}
    for row in data:
        server = row["Assigned_Server"]
        stats[server] = stats.get(server, 0) + 1

    return stats, len(data)
