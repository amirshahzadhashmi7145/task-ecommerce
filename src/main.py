import argparse
import logging
from src.api_client import CustomerAPIClient
from src.data_processor import CustomerDataProcessor
from src.exporter import DataExporter

def main():
    parser = argparse.ArgumentParser(description="Customer data pipeline")
    parser.add_argument("--base-url", default="https://reqres.in/api", help="API base URL")
    parser.add_argument("--api-key", default="reqres-free-v1", help="x-api-key for API")
    parser.add_argument("--output", default="sample_output.json", help="Output JSON path")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for deterministic fields")
    args = parser.parse_args()

    logging.basicConfig(
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        level=logging.INFO
    )

    client = CustomerAPIClient(args.base_url, api_key=args.api_key)
    raw = client.fetch_all_customers()

    processor = CustomerDataProcessor(seed=args.seed)
    ready = processor.process_customers(raw)

    exporter = DataExporter()
    payload = exporter.export(ready, args.output)

    print(f"Exported {payload['metadata']['total_customers']} customers → {args.output}")
    print("Quality:", payload["metadata"]["data_quality_summary"])

if __name__ == "__main__":
    main()
