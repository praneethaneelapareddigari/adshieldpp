from typing import Tuple, Dict, Any
import ipaddress

# Simple rule-based heuristics. Return (is_fraud, reason, score)
def apply_rules(event: Dict[str, Any]) -> Tuple[bool, str, float]:
    score = 0.0
    reasons = []

    # Rule 1: IP in private/reserved ranges showing ad traffic
    try:
        ip = ipaddress.ip_address(event["ip"])
        if ip.is_private or ip.is_reserved or ip.is_loopback:
            score += 0.5
            reasons.append("suspicious_ip_space")
    except Exception:
        score += 0.4
        reasons.append("malformed_ip")

    # Rule 2: Abnormally high click_rate or repeated user_agent
    feats = event.get("features", {})
    if feats.get("click_rate", 0) > 0.95:
        score += 0.4
        reasons.append("extreme_click_rate")

    if feats.get("ua_entropy", 1.0) < 0.1:
        score += 0.2
        reasons.append("low_ua_entropy")

    is_fraud = score >= 0.65
    reason = ",".join(reasons) if reasons else "rules_clear"
    return is_fraud, reason, min(score, 1.0)
