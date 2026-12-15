from google_sheet import GoogleSheet
from google_sheet_search import find_matching_rows

MY_CDS_SHEET_ID = "15LHBxW5-Ld_Dz6xSQbZQ--36qDiUpQEB0GfPuXgto8w"
MY_CDS_CELL_RANGE = "Brian Miller CD Collection!A1:AB11207"


def main():

    my_cd_collection_spreadsheet = GoogleSheet(MY_CDS_SHEET_ID)
    my_cd_collection_spreadsheet.connect_for_reading()
    # all_rows = my_cd_collection_spreadsheet.get_values(MY_CDS_CELL_RANGE)
    all_rows = my_cd_collection_spreadsheet.get_records(MY_CDS_CELL_RANGE)

    print(f"all_rows is of type {type(all_rows)}")

    print(f"count of all_rows list: {len(all_rows)}")

    artist_display_name = input("Enter artist display name: ")
    matching_rows = find_matching_rows(all_rows, "artist_display_name",
                       artist_display_name)
    print(f"count of matching_rows list: {len(matching_rows)}")

    for row in matching_rows:
        print(row)

if __name__ == "__main__":
    main()
