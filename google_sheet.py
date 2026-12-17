import os.path

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


READ_ONLY_SCOPE = ["https://www.googleapis.com/auth/spreadsheets.readonly"]


class GoogleSheet:
    def __init__(self, sheet_id):
        self.sheet_id = sheet_id
        self.creds = None
        self.service = None
        self.sheet = None
        self.all_values_in_range = None
        self.sheet_range = None


    def connect_for_reading(self):

        # The file token.json stores the user's access and refresh tokens, and is
        # created automatically when the authorization flow completes for the first
        # time.
        if os.path.exists("token.json"):
            self.creds = Credentials.from_authorized_user_file("token.json", READ_ONLY_SCOPE)
        # If there are no (valid) credentials available, let the user log in.
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                try:
                    self.creds.refresh(Request())
                except RefreshError:
                    self.creds = None
            if not self.creds or not self.creds.valid:
                flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", READ_ONLY_SCOPE
                )
                self.creds = flow.run_local_server(port=0)
            # Save the credentials for the next run
            with open("token.json", "w") as token:
                token.write(self.creds.to_json())

        self.service = build("sheets", "v4", credentials=self.creds)

        if self.service is not None:
            self.sheet = self.service.spreadsheets()


    # suggested by Claude Code:


#     def get_records(self, sheet_range: str = None) -> list[dict]:
    def get_records(self, sheet_range: str) -> list[dict]:
        """Treat the first row of the range as headers; return each later row as a dict."""
        rows = self.get_values(sheet_range)
        if not rows:
            return []
        headers = [h.strip() for h in rows[0]]
        records = []
        for row in rows[1:]:
            # The Sheets API drops trailing empty cells, so pad short rows
            padded = row + [""] * (len(headers) - len(row))
            records.append(dict(zip(headers, padded)))
        return records


    # code recommended by Claude Code AI:
    def get_headers(self, sheet_name: str) -> list[str]:
        """Return the values in row 1 of `sheet_name` (the column headers)."""
        result = (
            self.sheet.values()
            .get(spreadsheetId=self.sheet_id, range=f"'{sheet_name}'!1:1")
            .execute()
        )
        rows = result.get("values", [])
        return [h.strip() for h in rows[0]] if rows else []


    # def get_values(self, sheet_range: str | None) -> list[list[str]]:
    def get_values(self, sheet_range: str) -> list[list[str]]:

        if self.all_values_in_range is None or sheet_range != self.sheet_range:
            self.sheet_range = sheet_range
            result = (
                self.sheet.values()
                .get(spreadsheetId=self.sheet_id, range=self.sheet_range)
                .execute()
            )
            self.all_values_in_range = result.get("values", [])

        return self.all_values_in_range
