import pytest
from src.api_client import CustomerAPIClient
from src.data_processor import CustomerDataProcessor

@pytest.mark.integration
def test_live_minimal():
    client = CustomerAPIClient("https://reqres.in/api", api_key="reqres-free-v1")
    raw = client.fetch_all_customers()
    assert len(raw) >= 1
    ready = CustomerDataProcessor(seed=0).process_customers(raw)
    assert all("customer_id" in c for c in ready)
