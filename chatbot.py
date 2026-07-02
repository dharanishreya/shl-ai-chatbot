import json

CATALOG_FILE = "data/shl_product_catalog.json"


def load_catalog():
    with open(CATALOG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def search_catalog(query):
    catalog = load_catalog()
    query = query.lower()

    results = []

    for item in catalog:
        searchable = (
            item.get("name", "") + " " +
            item.get("description", "") + " " +
            " ".join(item.get("keys", [])) + " " +
            " ".join(item.get("job_levels", []))
        ).lower()

        score = 0

        for word in query.split():
            if word in searchable:
                score += 1

        if score > 0:
            results.append((score, item))

    results.sort(key=lambda x: x[0], reverse=True)

    return results[:10]


if __name__ == "__main__":

    while True:

        query = input("\nAsk (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        matches = search_catalog(query)

        if not matches:
            print("\nNo matching assessments found.")
            continue

        print("\nTop Recommendations\n")

        for i, (_, item) in enumerate(matches, 1):
            print("=" * 60)
            print(f"{i}. {item['name']}")
            print("Duration :", item.get("duration", "N/A"))
            print("Levels   :", ", ".join(item.get("job_levels", [])))
            print("Category :", ", ".join(item.get("keys", [])))
            print("Remote   :", item.get("remote"))
            print("Adaptive :", item.get("adaptive"))
            print("Link     :", item.get("link"))