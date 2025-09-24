from app.rules import apply_rules

def test_rule_private_ip():
    event = {"ip":"10.1.2.3","features":{"click_rate":0.1,"ua_entropy":0.5}}
    is_fraud, reason, score = apply_rules(event)
    assert "suspicious_ip_space" in reason
    assert score >= 0.5

def test_rule_extreme_click_rate():
    event = {"ip":"8.8.8.8","features":{"click_rate":0.99,"ua_entropy":0.9}}
    is_fraud, reason, score = apply_rules(event)
    assert "extreme_click_rate" in reason
    assert score >= 0.4
