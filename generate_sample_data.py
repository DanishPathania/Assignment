import csv
import datetime
import random

def generate_data(filename="data.csv", num_rows=10000):
    start_time = datetime.datetime(2024, 1, 1, 0, 0, 0)
    price = 45000.0
    
    # Ensure reproducibility for the generated sample file
    random.seed(42)
    
    with open(filename, mode='w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['timestamp', 'open', 'high', 'low', 'close', 'volume_btc', 'volume_usd'])
        
        for i in range(num_rows):
            timestamp = (start_time + datetime.timedelta(minutes=i)).strftime('%Y-%m-%d %H:%M:%S')
            
            # Simple random walk for prices
            change = random.normalvariate(0, 15)
            open_price = round(price, 2)
            close_price = round(price + change, 2)
            high_price = round(max(open_price, close_price) + abs(random.normalvariate(0, 5)), 2)
            low_price = round(min(open_price, close_price) - abs(random.normalvariate(0, 5)), 2)
            
            volume_btc = round(random.uniform(0.1, 150.0), 6)
            volume_usd = round(volume_btc * close_price, 2)
            
            writer.writerow([timestamp, open_price, high_price, low_price, close_price, volume_btc, volume_usd])
            price = close_price

    print(f"Generated sample dataset with {num_rows} rows at {filename}")

if __name__ == "__main__":
    generate_data()
