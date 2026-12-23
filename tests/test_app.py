from fastapi.testclient import TestClient

from app import main, pipeline

client = TestClient(main.app)


def test_health_and_home():
    assert client.get("/health").json() == {"ok": True}
    assert "Content Studio" in client.get("/").text


def test_short_topic_rejected():
    assert client.post("/api/jobs", json={"topic": "a"}).status_code == 422


def test_job_completes(monkeypatch):
    monkeypatch.setattr(pipeline, "run", lambda topic, on_stage: f"# {topic}")
    main.jobs["t"] = {"status": "running", "done": 0, "report": ""}
    main.busy.acquire()
    main.work("t", "Health AI")
    assert client.get("/api/jobs/t").json()["report"] == "# Health AI"


def test_crew_has_five_agents(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "dummy")
    assert len(pipeline.build_crew().agents) == 5
