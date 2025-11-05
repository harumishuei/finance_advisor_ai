#!/usr/bin/env python
import sys
import warnings

from finance_advisor.crew import FinanceAdvisor

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information


def run():
    """
    Kick off the FinancialAdvisor crew with the specified topic.
    """
    inputs = {
        'url': 'https://go.invoy.jp/how-to-invoice/%E9%80%80%E8%81%B7%E9%87%91%E3%81%AE%E5%8B%98%E5%AE%9A%E7%A7%91%E7%9B%AE%E3%81%AF4%E3%83%91%E3%82%BF%E3%83%BC%E3%83%B3%E3%81%A7%E6%B1%BA%E3%81%BE%E3%82%8B%EF%BC%81%E4%BB%95%E8%A8%B3%E3%81%8B%E3%82%89/'
    }

    FinanceAdvisor().crew().kickoff(inputs=inputs)

if __name__ == "__main__":
    run()

# def train():
#     """
#     Train the crew for a given number of iterations.
#     """
#     inputs = {
#         "topic": "AI LLMs"
#     }
#     try:
#         MyRetailAdvisor().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

#     except Exception as e:
#         raise Exception(f"An error occurred while training the crew: {e}")

# def replay():
#     """
#     Replay the crew execution from a specific task.
#     """
#     try:
#         MyRetailAdvisor().crew().replay(task_id=sys.argv[1])

#     except Exception as e:
#         raise Exception(f"An error occurred while replaying the crew: {e}")

# def test():
#     """
#     Test the crew execution and returns the results.
#     """
#     inputs = {
#         "topic": "AI LLMs"
#     }
#     try:
#         MyRetailAdvisor().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

#     except Exception as e:
#         raise Exception(f"An error occurred while replaying the crew: {e}")
