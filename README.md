# AWS Bedrock & Claude 4 Model Access: Terminal Commands

## Table of Contents
- [Prerequisites](#prerequisites)
- [Updating AWS CLI to the Latest Version](#updating-aws-cli-to-the-latest-version)
- [Testing Access to Claude 4 via AWS CLI](#testing-access-to-claude-4-via-aws-cli)
- [Troubleshooting](#troubleshooting)
- [Model Reference](#model-reference)
- [Quickstart: Strands Agents](#quickstart-strands-agents)
- [Strands Agents Setup & Testing](#strands-agents-setup--testing)
  - [Prerequisites](#prerequisites-1)
  - [Installation](#installation)
  - [Basic Agent Example](#basic-agent-example)
  - [Advanced Agent with Tools](#advanced-agent-with-tools)
  - [Available Tools](#available-tools)
  - [Model Configuration](#model-configuration)
  - [Troubleshooting](#troubleshooting-1)
  - [Project Structure](#project-structure)
  - [Requirements File](#requirements-file)

---

This project demonstrates how to access and test Anthropic's Claude 4 (and other models) using the AWS CLI and Amazon Bedrock.

## Prerequisites
- AWS CLI v2 installed and updated
- AWS credentials configured (`aws configure`)
- Permissions to use Bedrock (`bedrock:InvokeModel`)
- Supported AWS region (e.g., `us-east-1`)

## Updating AWS CLI to the Latest Version
To ensure you have the latest AWS CLI:

```bash
sudo rm -rf /usr/local/aws-cli
sudo rm /usr/local/bin/aws
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install --update
aws --version
```

## Testing Access to Claude 4 via AWS CLI

1. **Prepare the Input File**

Create a file named `claude-payload.json` with the following content:

```json
{
  "prompt": "Hello, Claude! How are you?",
  "max_tokens_to_sample": 100
}
```

2. **Invoke the Model**

Run the following command to send a prompt to the Claude 4 model:

```bash
aws bedrock-runtime invoke-model \
  --model-id anthropic.claude-4 \
  --body fileb://claude-payload.json \
  --region us-east-1 \
  --content-type application/json \
  --output response.json
```
Run the following command to send a prompt to the NOVA MICRO model:

```bash
aws bedrock-runtime invoke-model \
  --model-id amazon.nova-micro-v1:0 \
  --body fileb://nova-payload.json \
  --region us-east-1 \
  --content-type application/json \
  response.json
```

**Note**: Nova models use a different payload format than Claude. Create `nova-payload.json` with:

```json
{
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "text": "Hello, Nova! How are you?"
        }
      ]
    }
  ]
}
```

- The `response.json` parameter is required to save the model's response to a file.
- You can view the output with:

```bash
cat response.json
```

## Troubleshooting
- If you see an error about a missing `outfile`, add the `--output response.json` parameter as shown above.
- If you get a permissions error, check your IAM policies for Bedrock access.

## Model Reference
- See `models.json` for a list of available models and their IDs.

---


---

## Quickstart: Strands Agents

This section provides a concise quickstart for using the Strands Agents SDK, based on the [official documentation](https://strandsagents.com/latest/documentation/docs/user-guide/quickstart/).

### 1. Install the SDK

Ensure you have Python 3.10+ installed. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # On macOS/Linux
# .venv\Scripts\activate.bat  # On Windows (CMD)
# .venv\Scripts\Activate.ps1  # On Windows (PowerShell)
```

Install the SDK and development tools:

```bash
pip install strands-agents strands-agents-tools strands-agents-builder
```

### 2. Configuring Credentials

Set up AWS credentials with permissions to invoke Claude 4 via Bedrock. You can use environment variables, `aws configure`, IAM roles, or Bedrock API keys. See [AWS model access docs](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access-modify.html).

### 3. Project Setup

Create your agent project structure:

```text
my_agent/
 ├── __init__.py
 ├── agent.py
 └── requirements.txt
```

Example `requirements.txt`:
```
strands-agents>=1.0.0
strands-agents-tools>=0.2.0
```

Example `agent.py`:
```python
from strands import Agent, tool
from strands_tools import calculator, current_time, python_repl

@tool
def letter_counter(word: str, letter: str) -> int:
    """
    Count occurrences of a specific letter in a word.
    """
    if not isinstance(word, str) or not isinstance(letter, str):
        return 0
    if len(letter) != 1:
        raise ValueError("The 'letter' parameter must be a single character")
    return word.lower().count(letter.lower())

agent = Agent(tools=[calculator, current_time, python_repl, letter_counter])

message = """
I have 4 requests:
1. What is the time right now?
2. Calculate 3111696 / 74088
3. Tell me how many letter R's are in the word 'strawberry' 🍓
4. Output a script that does what we just spoke about!
   Use your python tools to confirm that the script works before outputting it
"""
agent(message)
```

### 4. Running Agents

Run your agent with:

```bash
python -u my_agent/agent.py
```

### 5. Debug Logs

Enable debug logs for troubleshooting:

```python
import logging
from strands import Agent
logging.getLogger("strands").setLevel(logging.DEBUG)
logging.basicConfig(format="%(levelname)s | %(name)s | %(message)s", handlers=[logging.StreamHandler()])
agent = Agent()
agent("Hello!")
```

### 6. Model Providers

Strands defaults to Bedrock Claude 4 Sonnet. You can specify a model by ID:

```python
from strands import Agent
agent = Agent(model="anthropic.claude-sonnet-4-20250514-v1:0")
```

Or use a BedrockModel for more control:

```python
from strands.models import BedrockModel
bedrock_model = BedrockModel(model_id="anthropic.claude-sonnet-4-20250514-v1:0", region_name="us-west-2", temperature=0.3)
agent = Agent(model=bedrock_model)
```

Other providers supported: Anthropic, LiteLLM, Llama API, Mistral, Ollama, OpenAI, Writer, Cohere, and custom providers.

### 7. Capturing Streamed Data & Events

You can capture streaming events using async iterators or callback handlers. See the [official quickstart](https://strandsagents.com/latest/documentation/docs/user-guide/quickstart/) for code examples.

### 8. Next Steps

- [Examples](https://strandsagents.com/latest/documentation/docs/examples/)
- [Agent Loop](https://strandsagents.com/latest/documentation/docs/user-guide/concepts/agents/agent-loop/)
- [Observability](https://strandsagents.com/latest/documentation/docs/user-guide/observability-evaluation/observability/)
- [Operating Agents in Production](https://strandsagents.com/latest/documentation/docs/user-guide/deploy/operating-agents-in-production/)

For full details, visit the [Strands Agents Quickstart](https://strandsagents.com/latest/documentation/docs/user-guide/quickstart/).

---

## Strands Agents Setup & Testing

This section provides setup instructions and examples for using Strands Agents with AWS Bedrock models.

### Prerequisites
- Python 3.10+ installed
- Virtual environment activated
- AWS credentials configured with Bedrock permissions
- Access to Amazon Nova models in AWS Bedrock

### Installation

Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On macOS/Linux
```

Install the required Strands packages:
```bash
pip install strands-agents strands-agents-tools strands-agents-builder
```

### Basic Agent Example

Create a simple agent (`agent.py`):
```python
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
```

Run the agent:
```bash
python -u agent.py
```

### Advanced Agent with Tools

Create an advanced agent with multiple tools (`advanced_agent.py`):
```python
from strands import Agent, tool
from strands.models import BedrockModel
from strands_tools import calculator, current_time, python_repl

@tool
def letter_counter(word: str, letter: str) -> int:
    """
    Count occurrences of a specific letter in a word.
    """
    if not isinstance(word, str) or not isinstance(letter, str):
        return 0
    if len(letter) != 1:
        raise ValueError("The 'letter' parameter must be a single character")
    return word.lower().count(letter.lower())

# Create a Bedrock model instance for Nova Micro
bedrock_model = BedrockModel(
    model_id="amazon.nova-micro-v1:0",
    region_name="us-east-1"
)

# Create an agent with tools
agent = Agent(
    model=bedrock_model,
    tools=[calculator, current_time, python_repl, letter_counter]
)

message = """
I have 4 requests:
1. What is the time right now?
2. Calculate 3111696 / 74088
3. Tell me how many letter R's are in the word 'strawberry' 🍓
4. Output a script that does what we just spoke about!
   Use your python tools to confirm that the script works before outputting it
"""

agent(message)
```

Run the advanced agent:
```bash
python -u advanced_agent.py
```

### Available Tools

The `strands-agents-tools` package includes:
- `calculator` - Mathematical calculations
- `current_time` - Get current date/time
- `python_repl` - Execute Python code
- `markdownify` - Convert HTML to Markdown
- `readabilipy` - Extract readable content from web pages
- `slack_bolt` - Slack integration
- `sympy` - Symbolic mathematics
- `pillow` - Image processing

### Model Configuration

You can specify different Nova models:
```python
# Nova Micro (fastest, most cost-effective)
bedrock_model = BedrockModel(model_id="amazon.nova-micro-v1:0", region_name="us-east-1")

# Nova Lite (balanced performance)
bedrock_model = BedrockModel(model_id="amazon.nova-lite-v1:0", region_name="us-east-1")

# Nova Pro (higher capability)
bedrock_model = BedrockModel(model_id="amazon.nova-pro-v1:0", region_name="us-east-1")
```

### Troubleshooting

**Permission Errors**: Ensure your AWS role has the following permissions:
- `bedrock:InvokeModel`
- `bedrock:InvokeModelWithResponseStream`

**Model Access**: Request access to Nova models in the AWS Bedrock console if you get "Model not found" errors.

**Region Issues**: Ensure you're using the correct region where your models are available (typically `us-east-1`).

### Project Structure
```
your-project/
├── .venv/                 # Virtual environment
├── agent.py              # Basic agent example
├── advanced_agent.py     # Advanced agent with tools
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

### Requirements File
Create a `requirements.txt` with:
```
strands-agents>=1.0.0
strands-agents-tools>=0.2.0
strands-agents-builder>=0.1.0
```





