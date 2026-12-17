import sys
import tomllib
from pathlib import Path

from google_sheet import GoogleSheet
from google_sheet_search import find_matching_rows


CONFIG_PATH = Path(__file__).with_name("config.toml")

PLACEHOLDERS = [ "TO BE FILLED IN", "    -  -", "0000-00-00", "  :" ]


# This method suggested by Claude Code
def load_config(path: Path = CONFIG_PATH) -> dict:
    try:
        with path.open("rb") as f:        # tomllib requires binary mode
            return tomllib.load(f)["cd_collection"]
    except FileNotFoundError:
        sys.exit(f"Config file not found {path}\n"
                 f"Copy config.example.toml to config.toml and fill it in.")


# These lines copied from Claude Code suggestion
config = load_config()
MY_CDS_SHEET_ID = config["sheet_id"]
MY_CDS_MAIN_SHEET_NAME = config["main_sheet_name"]
MY_CDS_CELL_RANGE = f"'{MY_CDS_MAIN_SHEET_NAME}'!{config['cell_range']}"


class CompactDiscCollection:

    def __init__(self):
        self.all_rows = None
        self.my_cd_collection_spreadsheet = None
        self.column_names = []


    def read_all_cds_from_google_sheets(self):
        self.my_cd_collection_spreadsheet = GoogleSheet(MY_CDS_SHEET_ID)
        self.my_cd_collection_spreadsheet.connect_for_reading()

        print("Getting all records. Please wait...")
        self.column_names = self.my_cd_collection_spreadsheet.get_headers(MY_CDS_MAIN_SHEET_NAME)
        print(f"column names: {self.column_names}")

        # all_rows = my_cd_collection_spreadsheet.get_values(MY_CDS_CELL_RANGE)
        self.all_rows = self.my_cd_collection_spreadsheet.get_records(MY_CDS_CELL_RANGE)
        # self.all_rows = self.my_cd_collection_spreadsheet.get_records()

        print(f"all_rows is of type {type(self.all_rows)}")

        print(f"count of all_rows list: {len(self.all_rows)}")


    def print_cd_info(self, cd_row: dict):
        print(f"{cd_row['id']}: {cd_row['artist_display_name']}: {cd_row['title']} (released: {cd_row['orig_album_release_date']})")


    def print_cds_by_artist(self, artist: str):
        matching_rows = find_matching_rows(self.all_rows, "artist_display_name",
                                       artist, sort_by="orig_album_release_date")
        print(f"count of matching_rows list: {len(matching_rows)}")

        for row in matching_rows:
            # print(f"row is of type {type(row)}")
            # print(row)
            self.print_cd_info(row)


def main():

    my_cd_collection = CompactDiscCollection()
    my_cd_collection.read_all_cds_from_google_sheets()

    while True:
        print()
        print("Options:")
        print()
        print("1. Show all CDs by one artist")
        print("Q. Quit")
        print()
        mode = input("Choose: ")
        if mode == "Q":
            break
        if mode == "1":
            artist_display_name = input("Enter artist display name: ")
            my_cd_collection.print_cds_by_artist(artist_display_name)


if __name__ == "__main__":
    main()
