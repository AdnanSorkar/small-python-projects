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
        data1 = record.split(",")

        if len(data1) == 3:
            driver_name = data1[0]
            distance = data1[1]
            duration = data1[2]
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

def analyze_trip_data(valid_records):
    analyzed_records = []
    
    for valid in valid_records:
        data2 = valid.split(",")
        driver_name = data2[0]
        distance = float(data2[1])
        duration = float(data2[2])
        print(f"Driver name : {driver_name}")
        print(f"Distance : {distance}")
        print(f"Duration : {duration}")
        
        avr_speed = (distance / duration)
        print(f"Average speed : {avr_speed} km/h")
        analyzed_records.append([driver_name, distance, duration, avr_speed])
    return analyzed_records


def calculate_trip_statistics(analyzed_records):
    
    distances = [record[1] for record in analyzed_records]
    total_distance = sum(distances)
    durations = [record[2] for record in analyzed_records]
    total_duration = sum(durations)
    
    overall_avr_speed = total_distance / total_duration
    
    avr_speeds = [record[3] for record in analyzed_records]
    highest_avr_speed = max(avr_speeds)
    
    return total_distance, total_duration, overall_avr_speed, highest_avr_speed


def display_trip_summary(valid_records, invalid_records, statistics):
    print("Total valid trips:", len(valid_records))
    print("Total invalid trips:", len(invalid_records))
    total_distance, total_duration, overall_avr_speed, highest_avr_speed = statistics
    
    print(f"Total distance: {total_distance} km")
    print(f"Total driving duration: {total_duration} hours")
    print(f"Overall average speed: {overall_avr_speed} km/h")
    print(f"Highest average speed: {highest_avr_speed} km/h")


def main():
    pass


if __name__ == "__main__":
    main()