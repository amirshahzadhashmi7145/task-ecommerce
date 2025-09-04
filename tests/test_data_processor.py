from src.data_processor import CustomerDataProcessor

def test_transform_and_quality_and_dedupe():
    raw = [
        {"id":1,"email":"ok@x.com","first_name":"A","last_name":"B"},
        {"id":2,"email":None,"first_name":None,"last_name":None},
        {"id":1,"email":None,"first_name":"A","last_name":None}, # duplicate worse
    ]
    proc = CustomerDataProcessor(seed=1)
    out = proc.process_customers(raw)
    by_id = {c["customer_id"]: c for c in out}
    assert set(by_id.keys()) == {1,2}
    assert by_id[1]["full_name"] == "A B"
    assert by_id[2]["email_domain"] == "unknown"
    assert by_id[2]["data_quality_score"] < by_id[1]["data_quality_score"]
