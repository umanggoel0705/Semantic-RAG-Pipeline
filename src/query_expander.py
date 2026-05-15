class MockGenerativeModel:

    def expand_query(self, query):

        query_lower = query.lower()

        expanded_query = query

        # Peak Load Queries
        if any(word in query_lower for word in [
            "peak",
            "traffic",
            "load",
            "scaling"
        ]):

            expanded_query += (
                " high traffic scalability "
                "auto scaling load balancing "
                "horizontal scaling distributed systems"
            )

        # Failure Queries
        if any(word in query_lower for word in [
            "failure",
            "failures",
            "crash",
            "fault",
            "downtime"
        ]):

            expanded_query += (
                " fault tolerance redundancy "
                "failover replication recovery "
                "high availability"
            )

        # Latency Queries
        if any(word in query_lower for word in [
            "latency",
            "slow",
            "response",
            "performance"
        ]):

            expanded_query += (
                " caching optimization "
                "asynchronous processing "
                "memory cache response time"
            )

        return expanded_query