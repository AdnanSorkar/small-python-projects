def load_trip_data():
    with open("data/trips.txt", "r") as file:
        records = []
        for line in file:
            records.append(line.strip())
    return records


def validate_trip_data(records):
    valid_records = []
    invalid_records = []

    for record in records:
        data = record.split(",")
        valid_records.append(record) if len(data) == 3 else invalid_records.append(record)
    return valid_records, invalid_records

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