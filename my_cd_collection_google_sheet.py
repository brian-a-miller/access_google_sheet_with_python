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
# MY_CDS_CELL_RANGE = f"'{MY_CDS_MAIN_SHEET_NAME}'!{config['cell_range']}"


def print_cd_info(cd_row: dict):
    print(f"{cd_row['id']} (purchased: {cd_row['purchase_date']}): {cd_row['artist_display_name']}: {cd_row['title']} (released: {cd_row['orig_album_release_date']})")


class CompactDiscCollection:

    def __init__(self):
        self.all_rows = None
        self.my_cd_collection_spreadsheet = None
        self.column_names = []


    # TODO: add comments
    def read_all_cds_from_google_sheets(self):
        self.my_cd_collection_spreadsheet = GoogleSheet(MY_CDS_SHEET_ID)
        self.my_cd_collection_spreadsheet.connect_for_reading()

        print("Getting all records. Please wait...")
        self.column_names = self.my_cd_collection_spreadsheet.get_headers(MY_CDS_MAIN_SHEET_NAME)
        print(f"column names: {self.column_names}")

        # all_rows = my_cd_collection_spreadsheet.get_values(MY_CDS_CELL_RANGE)
        # self.all_rows = self.my_cd_collection_spreadsheet.get_records(MY_CDS_CELL_RANGE)
        # self.all_rows = self.my_cd_collection_spreadsheet.get_records()
        self.all_rows = self.my_cd_collection_spreadsheet.get_records(f"'{MY_CDS_MAIN_SHEET_NAME}'")

        print(f"all_rows is of type {type(self.all_rows)}")

        print(f"count of all_rows list: {len(self.all_rows)}")


    # TODO: add comments
    def print_cds_by_artist(self, artist: str):

        desired_sort_order = None
        while desired_sort_order not in self.column_names:
            print(self.column_names)
            desired_sort_order = input("Which column do you want to sort results by? ")

        matching_rows = find_matching_rows(self.all_rows,
                                           "artist_display_name",
                                           artist,
                                           # sort_by="orig_album_release_date")
                                           sort_by=desired_sort_order)
        print(f"count of matching_rows list: {len(matching_rows)}")

        for row in matching_rows:
            # print(f"row is of type {type(row)}")
            # print(row)
            print_cd_info(row)


def main():

    my_cd_collection = CompactDiscCollection()
    my_cd_collection.read_all_cds_from_google_sheets()

    while True:
        print()
        print("Options:")
        print()
        print("1. Show all CDs by one artist")
        print("2. ")
        print("3. ")
        print("4. ")
        print("5. ")
        print("6. ")
        print("7. ")
        print("8. ")
        print("9. ")
        print("10. ")
        print("Q. Quit")
        print()
        mode = input("Choose: ")
        if mode == "Q":
            break
        elif mode == "1":
            artist_display_name = input("Enter artist display name: ")
            my_cd_collection.print_cds_by_artist(artist_display_name)
        else:
            print("Sorry, that option has not been implemented yet.")


if __name__ == "__main__":
    main()
