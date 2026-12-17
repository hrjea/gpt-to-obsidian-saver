"""Exercise Diagram Design against a disposable Vault with no application launch."""
import importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "diagram_host", Path(__file__).resolve().parents[1] / "native-host" / "native-open-obsidian.py"
)
host = importlib.util.module_from_spec(spec)
spec.loader.exec_module(host)
handle_message, assert_raises = host.handle_message, host.assert_raises
ATTACHMENT_MARKER = host.ATTACHMENT_MARKER

with TemporaryDirectory() as tmp:
    base = Path(tmp)
    vault = base / "vault"
    vault.mkdir()
    # Isolate the real note writer and suppress application launch.
    destination = {"vaultPath": str(vault), "filePath": "Notes/Diagram.md", "htmlSaveDir": "Diagrams"}
    assert handle_message({"action": "ping", "diagram": destination}) == {
        "ok": True, "pong": True, "diagramNote": 1
    }
    assert_raises(lambda: handle_message({"action": "ping", "diagram": {
        **destination, "htmlSaveDir": "../other"
    }}), "path traversal")
    assert not (vault / "Diagrams").exists() and not (vault / "Notes").exists()
    diagram_file = base / "diagram.html"
    url = "https://chatgpt.com/s/synthetic-only"
    page = '<html><head><title>Example</title></head><body class="test"><svg><path/></svg></body></html>'
    diagram_file.write_text(page, encoding="utf-8")
    local_body = f"\n# Diagram Design\n{ATTACHMENT_MARKER}\n\n# Original\nQuestion\nAnswer"
    request = {
        "action": "save-note", **destination,
        "content": f'---\nchatgpt_share_url: "{url}"\nshare_scope: response\n---\n[Shared]({url})\n' + local_body,
        "diagramNote": {"shareUrl": url, "project": False, "language": "ko"},
        "attachmentNames": [diagram_file.name],
        "downloadedAttachments": [{"name": diagram_file.name, "sourcePath": str(diagram_file), "downloadId": 73}]
    }
    with patch.object(host, "maybe_open_saved_note") as opening:
        for bad in [
            {"content": local_body}, {"allowPartialAttachments": True}, {"downloadedAttachments": []},
            {"diagramNote": {"shareUrl": url, "project": True, "language": "ko"}},
            {"diagramNote": {"shareUrl": url + "?q=wrong", "project": False, "language": "ko"}},
            {"attachmentNames": ["mismatch.html"]}, {"content": request["content"] + ATTACHMENT_MARKER}
        ]:
            assert_raises(lambda: handle_message({**request, **bad}), "diagram")
        for invalid in ["<html>incomplete", page.replace("<svg>", ""), page.replace(
                "<svg>", '<a href="https://chatgpt.com/s/synthetic-different">원본 답변 보기</a><svg>')]:
            diagram_file.write_text(invalid, encoding="utf-8")
            assert_raises(lambda: handle_message(request), "diagram")
        assert opening.call_count == 0 and not (vault / "Diagrams").exists()
        diagram_file.write_text(page, encoding="utf-8")
        occupied = vault / "Notes"
        occupied.write_text("existing file", encoding="utf-8")
        try:
            handle_message(request)
            raise AssertionError("a file blocked the note directory")
        except OSError:
            pass
        assert occupied.read_text(encoding="utf-8") == "existing file"
        assert not list((vault / "Diagrams").glob("*")), "an incomplete save left an orphan diagram"
        occupied.rename(vault / "preserved.txt")
        with patch.object(host, "replace_attachment_marker", side_effect=OSError("write interrupted")):
            assert_raises(lambda: handle_message(request), "interrupted")
        assert not list((vault / "Diagrams").glob("*")), "rollback did not remove a new attachment"
        assert not list((vault / "Notes").glob("*")) and opening.call_count == 0
        result = handle_message(request)
        assert result["attachmentAudit"]["complete"] and result["attachmentAudit"]["writtenCount"] == 1
        linked = Path(result["attachments"][0]["path"]).read_text(encoding="utf-8")
        assert linked.count(url) == 1 and linked.index("원본 답변 보기") < linked.index("<svg>")
        assert diagram_file.read_text(encoding="utf-8") == page
        saved_note = Path(result["notePath"]).read_text(encoding="utf-8")
        assert saved_note.count(url) == 2 and ATTACHMENT_MARKER not in saved_note
        assert "../Diagrams/diagram.html" in saved_note and "Question\nAnswer" in saved_note
        diagram_file.write_text(linked, encoding="utf-8")
        second = handle_message(request)
        assert second["notePath"] != result["notePath"]
        assert Path(second["attachments"][0]["path"]).read_text(encoding="utf-8").count(url) == 1
        project = {**request, "diagramNote": {"shareUrl": "", "project": True, "language": "en"},
                   "content": "---\ntitle: Project\n---\n" + local_body}
        assert_raises(lambda: handle_message(project), "diagram")
        diagram_file.write_text(page, encoding="utf-8")
        private = handle_message(project)
        assert Path(private["attachments"][0]["path"]).read_text(encoding="utf-8") == page
        assert opening.call_count == 3

print("Diagram Design Vault self-test ok")
