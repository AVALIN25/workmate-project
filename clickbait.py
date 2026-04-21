import argparse
import csv
from tabulate import tabulate

def read_csv(files):
    data = []
    for file in files:
        with open(file, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
    return data

def filter_and_sort(data):
    filtered_data = []
    for row in data:
        ctr = float(row['ctr'])
        retention_rate = float(row['retention_rate'])
        if ctr > 15 and retention_rate < 40:
            filtered_data.append([row['title'], ctr, retention_rate])
    filtered_data.sort(key=lambda x: x[1], reverse=True)
    return filtered_data

def generate_report(files, report_name):
    data = read_csv(files)
    filtered_data = filter_and_sort(data)
    if filtered_data:
        print(tabulate(filtered_data, headers=["Title", "CTR", "Retention Rate"], tablefmt="grid"))
    else:
        print("Нет 'clickbait' видео.")

def main():
    parser = argparse.ArgumentParser(description="Generate a clickbait video report.")
    parser.add_argument('--files', nargs='+', required=True, help="List of CSV files to process.")
    parser.add_argument('--report', required=True, help="Name of the report (should be 'clickbait').")

    args = parser.parse_args()

    if args.report != "clickbait":
        print("Неверное имя отчета. Единственный допустимый отчет — 'clickbait'.")
        return

    generate_report(args.files, args.report)

if __name__ == "__main__":
    main()