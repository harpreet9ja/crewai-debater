#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from debate.crew import Debate

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        'motion': 'This house believes that Indian software Services companies will thrive in the age of AI.'
    }

    try:
        result = Debate().crew().kickoff(inputs=inputs)
        print("Crew execution result:", result.raw)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


