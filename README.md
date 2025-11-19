# Simple Strands Agent Example

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On macOS/Linux
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure AWS SSO:
```bash
aws configure sso
aws sso login --profile your-profile-name
```

4. Run the example:
```bash
source venv/bin/activate
export AWS_PROFILE=your-profile-name
python agent.py
```