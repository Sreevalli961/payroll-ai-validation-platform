from agents.discovery_agent import run as discovery
from agents.research_agent import run as research
from agents.qa_agent import run as qa
from agents.validation_agent import run as validation

request = "I worked 12 overtime hours but was paid only 8."

print("\n=== DISCOVERY AGENT ===")
task = discovery(request)
print(task)

print("\n=== RESEARCH AGENT ===")
research_data = research()
print(research_data)

print("\n=== QA AGENT ===")
qa_result = qa(research_data)
print(qa_result)

print("\n=== VALIDATION AGENT ===")
validation_result = validation(qa_result)
print(validation_result)