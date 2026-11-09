import json

import anthropic
import httpx

from tests.conftest import auth_header


def test_structured_bio_signal_changes_saved_rank(client, create_user_with_questionnaire, monkeypatch):
    responses = {
        "gender": 1, "budget": 1,
        "sleepSchedule": 0, "noise": 0,
    }
    user = create_user_with_questionnaire(email="user@mcgill.ca", responses=responses)
    peer = create_user_with_questionnaire(
        email="peer@mcgill.ca", responses={**responses, "cleanliness": 0},
    )
    headers = auth_header(user.id, user.email)
    query = f"user_id={user.id}"
    monkeypatch.setenv("MMR_EXPERIMENTAL_MATCHER", "1")
    monkeypatch.setenv("ANTHROPIC_BIO_SIGNALS", "1")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    calls = []

    def respond(request):
        payload = json.loads(request.content)
        calls.append(payload)
        assert payload["messages"] == [{"role": "user", "content": "I am spotless."}]
        assert payload["output_config"]["format"]["type"] == "json_schema"
        return httpx.Response(200, json={
            "id": "msg_test", "type": "message", "role": "assistant",
            "model": payload["model"], "stop_reason": "end_turn", "stop_sequence": None,
            "usage": {"input_tokens": 10, "output_tokens": 10},
            "content": [{"type": "text", "text": '{"cleanliness": 0, "noise": 3}'}],
        })

    client_class = anthropic.Anthropic
    monkeypatch.setattr(
        "anthropic.Anthropic",
        lambda **kwargs: client_class(
            **kwargs, http_client=httpx.Client(transport=httpx.MockTransport(respond)),
        ),
    )

    assert client.post(f"/api/matches/calculate?{query}", headers=headers).status_code == 200
    before = client.get(f"/api/matches/{user.id}", headers=headers).json()[0]["compatibility_score"]

    assert client.post(
        f"/api/profile/update?{query}", headers=headers, json={"bio": "I am spotless."},
    ).status_code == 200
    after = client.get(f"/api/matches/{user.id}", headers=headers).json()[0]["compatibility_score"]
    assert after > before
    breakdown = client.get(f"/api/matches/breakdown/{user.id}/{peer.id}", headers=headers)
    assert breakdown.json()["overall_score"] == after
    assert len(calls) == 1

    assert client.post(
        f"/api/profile/update?{query}", headers=headers, json={"bio": ""},
    ).status_code == 200
    cleared = client.get(f"/api/matches/{user.id}", headers=headers).json()[0]["compatibility_score"]
    assert cleared == before
    assert len(calls) == 1
