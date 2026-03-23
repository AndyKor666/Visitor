class ConsoleView:

    def show(self, results):

        print("=================================")
        print("--- VISITOR PATTERN EXECUTION ---")
        print("=================================")
        print(">> Starting processing of elements . . .")

        for i, res in enumerate(results, 1):
            print(f"Step {i}:")
            print("---------------------------------")
            print(res)
            print("---------------------------------")

        print(">> All elements processed successfully . . .")
        print(">> Summary: ")
        print(f"Total elements visited: {len(results)}")
        print("---------------------------------")
        print("=================================")