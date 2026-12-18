import csv
import math
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 load_analyzer.py <sample_results.csv>")
        sys.exit(1)
    
    path = sys.argv[1]
    print_report(summarize(load_results(path)))

def load_results(path):
    testresults = {}
    
    with open(path) as f:
        for line in csv.DictReader(f):
            if len(line) < 4:
                continue
            endpoint = line["endpoint"]
            latency = int(line["latency_ms"])
            
            if endpoint not in testresults:
                testresults[endpoint] = {"latencies": [], "errors": 0}
            testresults[endpoint]["latencies"].append(latency)
            if 500 <= int(line["status"]) <= 599:
                testresults[endpoint]["errors"] += 1
            
    return testresults       



def pct(values, p):
    if not values:
        return None
    newvalues = sorted(values)
    rank = math.ceil(p/100 * len(newvalues))
    return newvalues[rank - 1]



def summarize(results):
    result_summary = {}
    
    
    for path, items in results.items():
        lat = items["latencies"]
        result_summary[path] = {"count": len(lat), "p50": pct(lat, 50), "p90": pct(lat, 90), "p99": pct(lat, 99),
                                 "error_rate": round(items["errors"]/len(lat) * 100, 1)   }
    
    return result_summary



def print_report(summary):
    print(f"{'endpoint':<12}{'count':>4}{'p50':>8}{"p90":>8}{"p99":>8}{'errors':>8}")

    ordered = sorted(summary.items(), key=lambda p:p[1]["p99"], reverse=True)
    for endpoint, stats in ordered:
        print(f"{endpoint:<12}{stats['count']:>4}{stats['p50']:>8}{stats['p90']:>8}{stats['p99']:>8}{stats["error_rate"]:>8}%")
    


if __name__ == "__main__":
    main()