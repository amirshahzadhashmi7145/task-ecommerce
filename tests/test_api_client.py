import responses
from src.api_client import CustomerAPIClient

@responses.activate
def test_retry_and_pagination():
    base = "https://reqres.in/api/users"

    # page=1: first 500, then 200 with total_pages=2
    responses.add(responses.GET, base, status=500)
    responses.add(
        responses.GET, base,
        json={"page":1,"total_pages":2,"data":[{"id":1,"email":"a@x.com","first_name":"A","last_name":"L"}]},
        status=200
    )
    # page=2: 200
    responses.add(
        responses.GET, base,
        match=[responses.matchers.query_param_matcher({"page":"2"})],
        json={"page":2,"total_pages":2,"data":[{"id":2,"email":"b@x.com","first_name":"B","last_name":"M"}]},
        status=200
    )

    client = CustomerAPIClient("https://reqres.in/api", api_key="reqres-free-v1")
    data = client.fetch_all_customers()
    assert {d["id"] for d in data} == {1,2}
