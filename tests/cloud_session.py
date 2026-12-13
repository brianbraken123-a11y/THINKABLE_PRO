"""Check user-level discovery outside the checkout and render with the discovered engine."""
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "affiliate-video-production"


def rpc(server, number, method, params):
    request = dict(jsonrpc="2.0", id=number, method=method, params=params)
    print(json.dumps(request), file=server.stdin, flush=True)
    for line in server.stdout:
        reply = json.loads(line)
        if reply.get("id") == number:
            if "error" in reply:
                raise RuntimeError(reply["error"])
            return reply["result"]
    raise RuntimeError("Codex app-server exited before replying")


def check(server, cwd, photo):
    rpc(server, 1, "initialize", {"clientInfo": {"name": "affiliate-test", "version": "1"}})
    thread = rpc(server, 2, "thread/start", {"cwd": cwd, "ephemeral": True})
    print("Thread", thread["thread"]["id"])
    data = rpc(server, 3, "skills/list", {"cwds": [cwd], "forceReload": True})["data"][0]
    skill = next((s for s in data["skills"] if s["enabled"] and s["name"] == NAME), None)
    if not skill or "Skill Affiliate" not in skill["description"]:
        raise RuntimeError("Skill or trigger missing")
    path = Path(skill["path"]).resolve()
    if path != ROOT / ".agents" / "skills" / NAME / "SKILL.md":
        raise RuntimeError(f"Unexpected skill path: {path}")
    print("Discovered", path)
    with tempfile.TemporaryDirectory(dir=ROOT / "output") as work:
        output = Path(work) / "probe.mp4"
        props = json.loads((ROOT / "tests/sample.json").read_text())
        props["photo"] = str(photo.relative_to(ROOT / "public"))
        result = rpc(server, 4, "command/exec", {
            "cwd": str(ROOT),
            "command": ["node_modules/.bin/remotion", "render", "Affiliate", str(output),
                        "--frames=0-29", "--props=" + json.dumps(props)],
            "timeoutMs": 120000,
            "sandboxPolicy": {"type": "workspaceWrite", "writableRoots": [work], "networkAccess": True},
        })
        if result["exitCode"]:
            raise RuntimeError(result["stderr"][-1200:] + result["stdout"][-500:])
        streams = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", "-show_streams", "-of", "json", output
        ]))["streams"]
        if not any(s["codec_name"] == "h264" and s["nb_frames"] == "30" for s in streams):
            raise RuntimeError("Expected 30 H.264 frames")
        print("PASS Remotion Affiliate, 30 frames")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=ROOT / "public/products") as assets, \
            tempfile.TemporaryDirectory() as cwd, subprocess.Popen(
        ["codex", "app-server"], cwd=cwd, stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, text=True
    ) as server:
        photo = Path(assets) / "titik.png"
        try:
            fixtures = Path(cwd) / "public/products"
            fixtures.mkdir(parents=True)
            subprocess.run(["python3", str(ROOT / "tests/product.py")], cwd=cwd, check=True)
            photo.write_bytes((fixtures / "titik.png").read_bytes())
            check(server, cwd, photo)
        finally:
            server.terminate()
