# Release Agent AI

## Run

```bash
python app/main.py
```

feat: introduce AI-based Release Manager agent with tool-calling, planning, and risk scoring

- Added modular project structure for release-agent
- Implemented ReleaseAgent with planning loop and orchestration
- Integrated Jenkins tool for UI, backend, and test pipeline status
- Integrated Kubernetes tool to monitor Magenta pod health
- Added Log tool for basic error signal collection
- Introduced RiskEngine to compute release risk score (0–100)
- Added DecisionEngine for GO / NO-GO decisions based on risk threshold
- Implemented MemoryStore to persist past release decisions
- Added configuration layer for environment-specific settings
- Created reusable HTTP client utility
- Provided entry point (main.py) to execute full agent workflow

This enables automated release readiness checks with:

- Build validation
- Environment health verification
- Historical awareness
- Risk-based decision making

Foundation for future enhancements:

- LLM-based reasoning
- Slack integration
- Auto release triggering
- Advanced observability analysis

upgrade this into:

### 1. FastAPI service (real backend API)

### 2. Slack bot (approve / reject release)

### 3. Kubernetes deployment of the agent itself

### 4. LLM reasoning layer (“why NO-GO?” explanations)
