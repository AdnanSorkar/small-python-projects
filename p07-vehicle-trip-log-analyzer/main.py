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

        if len(data) == 3:
            driver_name = data[0]
            distance = data[1]
            duration = data[2]
            try:
                distance = float(distance)
                duration = float(duration)
            except ValueError:
                print("Invalid numbers.")
                invalid_records.append(record)
            else:
                if distance > 0 and duration > 0:  valid_records.append(record)
                else:  invalid_records.append(record)
        else:
            print("Not added. Enter three data.")
            invalid_records.append(record)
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