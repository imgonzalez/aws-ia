from strands import Agent
from strands.models import BedrockModel

# Create a Bedrock model instance for Nova Micro
bedrock_model = BedrockModel(
    model_id="amazon.nova-micro-v1:0",
    region_name="us-east-1"
)

# Create an agent with the Nova model
agent = Agent(model=bedrock_model)

# Ask the agent a question
agent("Tell me about agentic AI")