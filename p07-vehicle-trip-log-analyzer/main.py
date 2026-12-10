def load_trip_data():
    with open("data/trips.txt", "r") as file:
        records = []
        for line in file:
            records.append(line.strip())
    return records


def validate_trip_data(records):
    validRecords = []
    invalidRecords = []

    for record in records:
        print(record)


def analyze_trip_data():
    pass


def calculate_trip_statistics():
    pass


def display_trip_summary():
    pass


def main():
    pass


if __name__ == "__main__":
    main()