from etl.orchestrator import Orchestrator

if __name__ == "__main__":
    pipeline = Orchestrator("pipeline.yaml")
    pipeline.run()
