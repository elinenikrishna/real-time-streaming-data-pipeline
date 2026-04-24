from dataclasses import dataclass, asdict
import json
from pathlib import Path

@dataclass
class PipelineMetrics:
    total_events: int = 0
    processed_events: int = 0
    rejected_events: int = 0
    duplicate_events: int = 0
    high_risk_events: int = 0
    approved_events: int = 0
    declined_events: int = 0
    pending_events: int = 0

    def write(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(asdict(self), indent=2))
