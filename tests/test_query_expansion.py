from src.query_expander import MockGenerativeModel

def test_query_expansion():

    model = MockGenerativeModel()

    query = "How does the system handle peak load?"

    expanded = model.expand_query(query)

    assert len(expanded) > len(query)