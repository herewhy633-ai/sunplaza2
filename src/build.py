# สร้าง index.html จาก template.html + data.json
# ใช้: python src/build.py   (รันจากโฟลเดอร์ repository)
import json, pathlib
root = pathlib.Path(__file__).resolve().parent
tpl = (root / "template.html").read_text(encoding="utf-8")
data = json.loads((root / "data.json").read_text(encoding="utf-8"))
out = tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")), 1)
(root.parent / "index.html").write_text(out, encoding="utf-8")
print("index.html built:", len(out), "chars")
