import json

CATALOG_FILE = "data/shl_product_catalog.json"


def load_catalog():
    with open(CATALOG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    catalog = load_catalog()

    print(f"Total assessments: {len(catalog)}")

    print("\nFirst assessment:\n")
    print(catalog[0])