from menu_collector import collect_menu
from platform_finder import collect_links
from validator import validate_data

def main():
    print("Restaurant Data Enrichment Started")
    collect_menu()
    collect_links()
    validate_data()
    print("Processing Complete")

if __name__ == "__main__":
    main()
