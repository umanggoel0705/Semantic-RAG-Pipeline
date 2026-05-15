import json

class Benchmark:

    def run_benchmark(
        self,
        queries,
        retriever,
        query_expander
    ):

        benchmark_results = []

        for query in queries:

            # Strategy A
            results_a = retriever.retrieve(query)

            # Strategy B
            expanded_query = query_expander.expand_query(query)

            results_b = retriever.retrieve(expanded_query)

            benchmark_results.append({

                "query": query,

                "expanded_query": expanded_query,

                "strategy_a": results_a,

                "strategy_b": results_b
            })

        return benchmark_results

    def save_results(
        self,
        results,
        output_file="report/results.json"
    ):

        with open(output_file, "w") as f:
            json.dump(results, f, indent=4)