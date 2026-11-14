from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_env_example_points_at_the_public_host_and_has_no_live_token():
    text = (ROOT / ".env.example").read_text(encoding="utf-8")
    assert "PUBLIC_HOST=observatory.jasato.com" in text
    assert "replace-with-cloudflare-tunnel-token" in text
    assert "eyJ" not in text


def test_prod_overlay_binds_langfuse_to_loopback():
    text = (ROOT / "compose.prod.yaml").read_text(encoding="utf-8")
    assert "PUBLIC_HOST" in text
    assert "cloudflared" in text
    assert "127.0.0.1:3000:3000" in text
